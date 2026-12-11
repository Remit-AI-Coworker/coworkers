# Remit coworkers

Coworkers you can add to [Remit](https://remit-ai.app/), the private app for governed AI
coworkers. Each one is a specialist: the instructions it works by, the skills it brings, and the
tools and services it asks for.

Every coworker here is approved by the maintainer before it is released.

## Install one

1. Download a coworker's zip from the table below.
2. In Remit, open **Settings ▸ Coworkers ▸ Install a coworker**.
3. Choose **Bundle zip** and pick the file. If your browser has already unpacked it, choose
   **Local folder** and pick the folder.
4. Read what it may use and what it is told to do, then enable it. It stays off until you do.

Remit cannot install from this repository's address, or from GitHub's own **Download ZIP**.
Use the zips in the table.

To update a coworker, download its zip again and install it the same way. Remit does not tell
you when a newer version is here. If an update asks to use more than before, Remit switches the
coworker off until you review it.

If your organisation manages Remit, it may not allow coworkers from here.

## The coworkers

The table names the tools and services each coworker asks for. `shell` means it can run commands
on your computer. Remit still asks you before anything that needs your approval, and a service
works only once you have connected it. Remit's review screen also says whether a coworker may
send messages.

<!-- coworkers: written by scripts/coworkers.py catalogue -->

### General

| Coworker | What it does | Tools | Connects to | Version | Download |
|---|---|---|---|---|---|
| [Data Analyst](general/data-analyst/manifest.md) | Answers a business question from the warehouse, with the query shown | files, search, todo | databricks, databricks-sql | 2 | [data-analyst.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/data-analyst.zip) |
| [Design Reviewer](general/design-reviewer/manifest.md) | Compares what shipped to what was designed, and says exactly where they differ | files, search, todo | browser, canva, figma | 2 | [design-reviewer.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/design-reviewer.zip) |
| [Incident Scribe](general/incident-scribe/manifest.md) | Keeps the record of a live incident so the postmortem starts from evidence | files, search, shell, todo | github, jira, slack | 4 | [incident-scribe.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/incident-scribe.zip) |
| [Onboarding Guide](general/onboarding-guide/manifest.md) | Answers "how does this work here?" from the docs we actually have, and says when they don't | files, search, todo | backstage, confluence, github, glean, google_drive, notion, slack | 3 | [onboarding-guide.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/onboarding-guide.zip) |

### Security

| Coworker | What it does | Tools | Connects to | Version | Download |
|---|---|---|---|---|---|
| [AppSec Reviewer](security/appsec-reviewer/manifest.md) | Reviews a change for what an attacker can reach, and hands back the fix | code_files, git, search, shell, todo | github, gitlab | 3 | [appsec-reviewer.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/appsec-reviewer.zip) |
| [Wiz Security Analyst](security/wiz-security-analyst/manifest.md) | Turns what Wiz found into what to fix first, and who fixes it | files, search, todo | github, jira, wiz | 2 | [wiz-security-analyst.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/wiz-security-analyst.zip) |

<!-- end of coworkers -->

## Before you enable one

A coworker runs no code of its own. Its instructions still steer an assistant that can use your
files and your connected services, so read them first. Everything a coworker is told is in its
folder here, and Remit shows you the same text before you enable it.

Each release includes `SHA256SUMS`, which shows whether a zip downloaded whole. The zips are not
signed yet.

## Suggest a change

Open an issue to suggest a coworker or report a mistake. [CONTRIBUTING.md](CONTRIBUTING.md) says
what every coworker here must do. To report a security problem, see [SECURITY.md](SECURITY.md).

## Licence

[MIT](LICENSE). You may use, change and share these coworkers, at work or anywhere else. If you
pass on a copy, changed or not, keep the copyright notice and the licence text with it. Each zip
includes them.

This covers the coworkers here. Remit itself has [its own licence](https://remit-ai.app/licence/).

## Names

The licence does not cover Remit's name or logo. Please do not present a version you changed as
Remit's.


Product names such as Wiz, Databricks, Figma, Slack and GitHub belong to their owners. They are
used here only to say what a coworker works with. Their owners have not endorsed these coworkers.
