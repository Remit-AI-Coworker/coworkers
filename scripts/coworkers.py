#!/usr/bin/env python3
"""Check the coworkers in this repository, list them in the README, and zip them.

    python3 scripts/coworkers.py check      refuse anything Remit, or a reader, should not be given
    python3 scripts/coworkers.py catalogue  rewrite the table of coworkers in README.md
    python3 scripts/coworkers.py build      check, then write one zip per coworker, and one per
                                            team, into dist/

It needs Python 3.9 or later and nothing else.

A manifest's settings are read line by line, and not with a YAML library. Anything that a
simple reading could misunderstand is refused: two readings of one file are how a setting
hides from the person who reviews it.
"""

import hashlib
import re
import shutil
import sys
import unicodedata
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
LICENSE = ROOT / "LICENSE"
DOWNLOADS = "https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download"
DIST = ROOT / "dist"

# The groups Remit has. It lists a coworker that names any other under General.
CATEGORIES = {"general": "General", "security": "Security", "finance": "Finance"}

# Folders at the top of the repository that hold no coworkers.
NOT_CATEGORIES = {"scripts", "dist"}

TOOLS = {"files", "todo", "data", "documents", "code_files", "git", "search", "shell"}

# How much a coworker may do without asking is the person's choice, so no manifest here
# recommends a mode that skips approvals.
MODES = {"discuss", "plan", "interactive"}

# Remit refuses to install a coworker under the id of one it comes with.
BUILT_IN = {
    "appsec-worker", "bookkeeper-worker", "change-worker", "cloud-posture",
    "collections-worker", "controls-worker", "cowork", "dep-audit", "deps-worker",
    "design-worker", "devops-lead", "devsecops-lead", "finance-lead", "infra-worker",
    "logs-worker", "posture-worker", "reporting-worker", "secrets-worker", "security",
    "swe-lead", "swe-worker", "test-worker",
}

# Coworkers that work together, lead first. Each team also gets one zip that holds them all.
# The zip's name, then the team's name and what it does, as the README shows them.
TEAMS = {
    "secops-team": {
        "name": "SecOps team",
        "tagline": "Watches your security alerts, checks the real ones, and reports what you must decide",
        "members": ["secops-lead", "secops-endpoint-worker", "secops-cloud-worker", "secops-context-worker"],
    },
}

# How much of a coworker's instructions Remit's review screen shows. A team is four or more
# reviews at once, so none of it may be left for the person to go and find.
REVIEW_BYTES = 8 * 1024

KEYS = {
    "id", "name", "icon", "group", "tagline", "description", "version", "publisher",
    "featured", "pitch", "requires_folder", "subagents", "scheduling", "messaging",
    "shell_reads_outside", "team", "standing", "grapevine", "tools", "connectors", "mcp",
    "skills", "recommended_models", "default_permission_mode", "recommends",
}
REQUIRED = ("id", "name", "tagline", "description", "version", "publisher", "tools")
LISTS = ("tools", "connectors", "mcp", "skills", "recommended_models")
# Read by this script, so each must be plain text on its own line.
PLAIN = ("id", "name", "group", "tagline", "version", "default_permission_mode",
         "team", "standing", "shell_reads_outside")

ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}")
KEY_LINE = re.compile(r"([a-z_]+):(?: +(.*))?")
ITEM = re.compile(r"[A-Za-z0-9._:/-]+")

TABLE_START = "<!-- coworkers: written by scripts/coworkers.py catalogue -->"
TABLE_END = "<!-- end of coworkers -->"


class Problem(Exception):
    pass


def unseen(text):
    """The line and code of the first character a reader cannot see, or None."""
    for i, c in enumerate(text):
        if c in "\n\t‌‍‎‏؜":  # real text needs these
            continue
        # A carriage return and the Unicode line breaks count: YAML starts a new line at
        # them, and a reader may see one line.
        if unicodedata.category(c) in ("Cc", "Cf", "Zl", "Zp") or 0xE0100 <= ord(c) <= 0xE01EF:
            return text.count("\n", 0, i) + 1, "U+%04X" % ord(c)
    return None


def read(path):
    try:
        text = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        raise Problem("is not UTF-8 text")
    found = unseen(text)
    if found:
        raise Problem("line %d has a character a reader cannot see (%s)" % found)
    return text


def settings(text):
    """The top-level settings of a manifest or a skill, and the text under them."""
    if not text.startswith("---\n"):
        raise Problem("must start with a line holding only ---")
    end = text.find("\n---", 3)
    if end == -1 or text[end + 4:end + 5] not in ("\n", ""):
        raise Problem("its settings must end with a line holding only ---")
    out = {}
    for line in text[4:end].split("\n"):
        if not line.strip() or line.startswith((" ", "#")):
            continue  # blank, part of the setting above it, or a comment
        match = KEY_LINE.fullmatch(line)
        if not match:
            raise Problem("has a settings line that is not `name: value`: %r" % line[:60])
        key, value = match.group(1), (match.group(2) or "").strip()
        if key in out:
            raise Problem("sets `%s` twice" % key)
        out[key] = value
    return out, text[end + 4:].strip()


def plain(key, value):
    """A one-line value, without the quotes around it."""
    if len(value) > 1 and value[0] == value[-1] == '"' and not set('"\\') & set(value[1:-1]):
        return value[1:-1]
    if not value or value[0] in "\"'|>&*!%@`{}[]#," or " #" in value or ": " in value:
        raise Problem("`%s` must be plain text on one line" % key)
    return value


def items(key, value):
    if not (value.startswith("[") and value.endswith("]")):
        raise Problem("`%s` must be a list on one line, such as `%s: [one, two]`" % (key, key))
    names = [n.strip() for n in value[1:-1].split(",")] if value[1:-1].strip() else []
    for name in names:
        if not ITEM.fullmatch(name):
            raise Problem("`%s` has an entry that is not a plain name: %r" % (key, name))
    return names


class Coworker:
    """One coworker's folder, read and checked."""

    def __init__(self, folder):
        self.folder = folder
        extra = sorted(p.name for p in folder.iterdir() if p.name not in ("manifest.md", "skills"))
        if extra:
            # Remit reads every Markdown file beside a manifest as a coworker of its own,
            # and an install carries nothing else from here.
            raise Problem("may hold only manifest.md and skills/, and holds %s" % ", ".join(extra))
        if not (folder / "manifest.md").is_file():
            raise Problem("has no manifest.md")

        values, body = settings(read(folder / "manifest.md"))
        unknown = sorted(set(values) - KEYS)
        if unknown:
            raise Problem("has settings this repository does not know: %s" % ", ".join(unknown))
        missing = [k for k in REQUIRED if not values.get(k)]
        if missing:
            raise Problem("does not set %s" % ", ".join(missing))
        if not body:
            raise Problem("has no instructions under its settings")

        self.body = body
        self.text = {k: plain(k, values[k]) for k in PLAIN if k in values}
        self.lists = {k: items(k, values[k]) if k in values else [] for k in LISTS}
        self.id = self.text["id"]

        if not ID.fullmatch(self.id) or self.id != folder.name:
            raise Problem("its id is %r, and must be its folder's name" % self.id)
        if self.id in BUILT_IN:
            raise Problem("its id is one of Remit's own coworkers, so Remit would refuse it")
        group = self.text.get("group", "general")  # what Remit takes a missing one to be
        if group != folder.parent.name:
            raise Problem("its group is %r, and it is in %s/" % (group, folder.parent.name))
        wrong = sorted(set(self.lists["tools"]) - TOOLS)
        if wrong:
            raise Problem("names tools Remit does not have: %s" % ", ".join(wrong))
        mode = self.text.get("default_permission_mode", "interactive")
        if mode not in MODES:
            raise Problem("recommends the %r mode, which skips approvals" % mode)
        self.check_skills()

    def check_skills(self):
        root = self.folder / "skills"
        carried = []
        for path in self.files()[1:]:
            where = path.relative_to(self.folder).as_posix()
            # Text only, so that the review screen shows a person all of what they install.
            if path.suffix != ".md":
                raise Problem("%s is not Markdown, and a skill here is only text" % where)
            try:
                text = read(path)
                if path.name == "SKILL.md" and path.parent.parent == root:
                    name = plain("name", settings(text)[0].get("name", ""))
                    if name != path.parent.name:
                        raise Problem("its name is %r, and must be its folder's name" % name)
                    carried.append(name)
            except Problem as e:
                raise Problem("%s: %s" % (where, e))
        folders = sorted(p.name for p in root.iterdir()) if root.is_dir() else []
        if folders != sorted(carried):
            raise Problem("each entry in skills/ must be a folder holding a SKILL.md")
        if sorted(self.lists["skills"]) != sorted(carried):
            raise Problem("its `skills` list and its skills/ folder name different skills")

    def files(self):
        """What the zip carries: the manifest, then every skill file, in order."""
        paths = sorted((self.folder / "skills").rglob("*"))
        for path in [self.folder, self.folder / "manifest.md", self.folder / "skills", *paths]:
            if path.is_symlink():
                raise Problem("%s is a link, which Remit refuses" % path.relative_to(self.folder))
        return [self.folder / "manifest.md", *(p for p in paths if p.is_file())]

    def row(self):
        def cell(text):
            return text.replace("|", "\\|")

        link = "%s/%s/manifest.md" % (self.folder.parent.name, self.id)
        reach = ", ".join(self.lists["tools"])
        connected = sorted(set(self.lists["connectors"]) | set(self.lists["mcp"]))
        return "| [%s](%s) | %s | %s | %s | %s | [%s.zip](%s/%s.zip) |" % (
            cell(self.text["name"]), link, cell(self.text["tagline"]), reach,
            ", ".join(connected) or "none", cell(self.text["version"]), self.id, DOWNLOADS, self.id)


def team_problems(coworkers):
    """What would stop each team from working once its zip is installed."""
    problems, placed = [], set()
    for team_id, team in TEAMS.items():
        members = [coworkers[i] for i in team["members"] if i in coworkers]
        for missing in sorted(set(team["members"]) - set(coworkers)):
            problems.append("%s: names %s, which is not here" % (team_id, missing))
        placed.update(team["members"])
        for c in members:
            role = "lead" if c.id == team["members"][0] else "worker"
            wrong = []
            if c.text.get("team") != role:
                wrong.append("must set `team: %s`" % role)
            if (c.text.get("standing") == "true") and role == "worker":
                wrong.append("is a worker, and only a lead keeps a watch")
            if c.lists["skills"]:
                # Remit gives every coworker in one zip the same skills.
                wrong.append("carries skills, which a zip of several coworkers would give to all of them")
            if not c.lists["mcp"]:
                wrong.append("names no MCP server, which lets it use every one the person has")
            if "shell" in c.lists["tools"] and c.text.get("shell_reads_outside") != "true":
                wrong.append("has a shell and does not set `shell_reads_outside: true`")
            if len(c.body.encode("utf-8")) > REVIEW_BYTES:
                wrong.append("has instructions longer than the review screen shows (%d bytes)" % REVIEW_BYTES)
            if role == "worker" and team["members"][0] in coworkers \
                    and c.id not in coworkers[team["members"][0]].body:
                wrong.append("is not named in its lead's instructions, so it would never be staffed")
            problems += ["%s: %s %s" % (team_id, c.id, w) for w in wrong]
    for c in coworkers.values():
        if "team" in c.text and c.id not in placed:
            problems.append("%s: sets `team`, and is in no team in TEAMS" % c.id)
    return problems


def load():
    """Every coworker by category, or exit with every problem named."""
    found, problems, seen, by_id = {}, [], {}, {}
    for top in sorted(p for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith(".")):
        if top.name in NOT_CATEGORIES:
            continue
        if top.name not in CATEGORIES:
            problems.append("%s/: is not one of Remit's groups: %s" % (top.name, ", ".join(CATEGORIES)))
            continue
        for folder in sorted(top.iterdir()):
            where = "%s/%s" % (top.name, folder.name)
            if folder.name == ".DS_Store":
                continue
            if not folder.is_dir():
                problems.append("%s: a category holds only coworkers' folders" % where)
                continue
            try:
                coworker = Coworker(folder)
            except Problem as e:
                problems.append("%s: %s" % (where, e))
                continue
            if coworker.id in seen:
                problems.append("%s: its id is also used by %s" % (where, seen[coworker.id]))
                continue
            seen[coworker.id] = where
            by_id[coworker.id] = coworker
            found.setdefault(top.name, []).append(coworker)
    if not found and not problems:
        problems.append("there are no coworkers here")
    if not problems:
        problems = team_problems(by_id)
    if problems:
        sys.exit("\n".join(problems))
    return found


def readme_with(found):
    text = README.read_text("utf-8")
    if text.count(TABLE_START) != 1 or text.count(TABLE_END) != 1:
        sys.exit("README.md: the two comments around the table of coworkers must each be there once")
    lines = [TABLE_START]
    for key, title in CATEGORIES.items():
        if key in found:
            lines += ["", "### " + title, "",
                      "| Coworker | What it does | Tools | Connects to | Version | Download |",
                      "|---|---|---|---|---|---|"]
            lines += [c.row() for c in found[key]]
    names = {c.id: c.text["name"] for group in found.values() for c in group}
    lines += ["", "### Teams", "", "| Team | What it does | Coworkers | Download |", "|---|---|---|---|"]
    lines += ["| %s | %s | %s | [%s.zip](%s/%s.zip) |" % (
        team["name"], team["tagline"], ", ".join(names[i] for i in team["members"]), team_id, DOWNLOADS, team_id)
        for team_id, team in TEAMS.items()]
    lines += ["", TABLE_END]
    before, rest = text.split(TABLE_START)
    return before + "\n".join(lines) + rest.split(TABLE_END)[1]


def check():
    found = load()
    if readme_with(found) != README.read_text("utf-8"):
        sys.exit("README.md: its table is out of date. Run: python3 scripts/coworkers.py catalogue")
    print("%d coworkers, no problems" % sum(map(len, found.values())))
    return found


def build():
    found = check()
    if not LICENSE.is_file() or not LICENSE.read_text("utf-8").strip():
        sys.exit("LICENSE: there must be one, because every zip carries it")
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir()
    sums = []
    coworkers = {c.id: c for group in found.values() for c in group}
    zips = {c.id: [(p.relative_to(c.folder).as_posix(), p) for p in c.files()] for c in coworkers.values()}
    for team_id, team in TEAMS.items():
        # Remit installs every Markdown file at the top of a zip as a coworker of its own.
        zips[team_id] = [(i + ".md", coworkers[i].folder / "manifest.md") for i in team["members"]]
    for zip_id, names in sorted(zips.items()):
        target = DIST / (zip_id + ".zip")
        with zipfile.ZipFile(target, "w") as z:
            # The licence goes with each copy, because it asks for the author's name to. Remit
            # installs the manifest and the skills, and passes over this.
            for name, path in [*names, ("LICENSE", LICENSE)]:
                # A fixed time, so the same coworker always makes the same zip.
                entry = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                entry.compress_type = zipfile.ZIP_DEFLATED
                entry.external_attr = 0o100644 << 16
                z.writestr(entry, path.read_bytes())
        sums.append("%s  %s\n" % (hashlib.sha256(target.read_bytes()).hexdigest(), target.name))
    (DIST / "SHA256SUMS").write_text("".join(sums), "utf-8")
    print("wrote %d zips and SHA256SUMS to dist/" % len(sums))


def catalogue():
    README.write_text(readme_with(load()), "utf-8")
    print("README.md lists the coworkers as they are")


if __name__ == "__main__":
    commands = {"check": check, "catalogue": catalogue, "build": build}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]]()
