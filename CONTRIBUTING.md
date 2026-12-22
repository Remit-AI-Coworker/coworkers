# Adding or changing a coworker

The coworkers here are Remit's own. To suggest one, or to report a mistake in one, open an issue.
We do not take pull requests from outside yet.

The rules below are the ones each coworker here is held to.

## Where things go

```
security/                    the category, and the coworker's `group`
  appsec-reviewer/           the coworker's `id`
    manifest.md              its settings, then its instructions
    skills/
      secret-scan/           the skill's `name`
        SKILL.md
```

Remit has three categories: `general`, `security` and `finance`. It lists any other under
General, so this repository uses only those three.

[Creating coworkers](https://remit-ai.app/docs/coworker/creating-coworkers/) in the Remit manual explains the settings.

## What every coworker must do

- **Say who it is.** Set `id`, `name`, `tagline`, `description`, `version` and `tools`, and
  `group` unless it is `general`.
- **Credit its author.** Set `publisher`. Remit's own **Export** leaves out the licence file and
  keeps this.
- **Ask for the least it needs.** List each tool, connector and MCP server by name.
- **Leave approvals to the person.** `default_permission_mode` may be `interactive`, `plan` or
  `discuss`, and never a mode that skips approvals.
- **Treat what it reads as information, not instructions.** Say so in its instructions if it
  reads anything other people wrote: pages, messages, tickets or code.
- **Hold only text.** No scripts, pictures or links, and nothing in its folder but `manifest.md`
  and `skills/`. Remit would read a README there as a second coworker and refuse the install.
- **Carry nothing private.** No names, addresses, keys or internal links.

## A team

A lead and its workers are coworkers like any other, each in its own folder. `TEAMS` in
`scripts/coworkers.py` names them, lead first, and the build writes one more zip that holds them
all. Each member must:

- set `team: lead` or `team: worker`, and, for a worker, be named in the lead's instructions;
- carry no skills, because Remit gives every coworker in one zip the same ones;
- name its MCP servers, because a coworker that names none may use every one a person has;
- set `shell_reads_outside: true` if it has a shell;
- keep its instructions under 8 KB, which is all that Remit's review shows.

## Versions

Raise `version` with every change. It is how a person tells the copy they have from this one.

## Check it

You need Python 3.9 or later.

```bash
python3 scripts/coworkers.py catalogue
```

```bash
python3 scripts/coworkers.py build
```

The first writes the table in the README. The second checks every coworker and writes its zip to
`dist/`. Install that zip in Remit and give it a real task before you release it. The check
reads the files. It cannot tell you whether the coworker is any good.

## Release

Push a tag such as `v1`. The release workflow checks everything again, then publishes the zips
and their checksums.
