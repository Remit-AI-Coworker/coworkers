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

![Installing Spend Reviewer in Remit: open Settings and then Coworkers, choose Install a coworker and Bundle zip, pick spend-reviewer.zip, read what it may use and what it is told, then enable it.](.github/media/install.gif)

Remit cannot install from this repository's address, or from GitHub's own **Download ZIP**.
Use the zips in the table.

To update a coworker, download its zip again and install it the same way. Remit does not tell
you when a newer version is here. If an update asks to use more than before, Remit switches the
coworker off until you review it.

If your organisation manages Remit, it may not allow coworkers from here.

## Install a team

Some coworkers work together: a lead takes the job, and staffs workers when it needs them. A
team's zip holds all of them, so you install it once. The [teams](#teams) are under the table.

1. Download the team's zip, and install it as above. Remit shows one review for each coworker.
2. Read each one, then enable all of them. A lead cannot staff a worker that is off.
3. Start a chat with the lead, in an empty folder. Leave the workers to the lead.

### The SecOps team

The [SecOps Lead](security/secops-lead/manifest.md) keeps watch over your security alerts. It
asks you what to watch first, and saves your answers as notes that its workers read too.

- **It needs a source of alerts.** CrowdStrike, Wiz, PagerDuty, Datadog and GitHub are connectors
  in Remit. Splunk is an MCP server you add. For AWS or Google Cloud it uses their command line on
  your computer, signed in with an identity that can only read.
- **It only reads.** A person isolates the host, disables the account and closes the alert.
- **It asks before each new command.** If you approve the watch's commands for the conversation on
  its first sweep, a quiet sweep asks nothing. Staffing the workers always asks, so at night it
  waits for you.
- **It needs Remit 0.9.21 or later.** An earlier version cannot read a file or a security alert on
  GitHub.
- **Its workers have no MCP server's tools.** Remit gives those only to a conversation you opened
  in its window, so the lead does the Splunk searches. After you restart Remit, open the lead's
  conversation before its next sweep. If the lead says it has lost Splunk, switch Splunk off and
  on again under **Access** in its conversation.
- **Connect Jira with an API token, and leave Falcon MCP off.** Connected the other way, each takes
  its tools from an MCP server: the workers then have no Jira, and cannot read a host in
  CrowdStrike.

**Fit it to your organisation.** Most of what is yours goes in the lead's notes: which alerts
count, what is expected, who owns what, and who to call. To change what a coworker can reach, open
**Settings ▸ Coworkers** and click the pencil beside its name:

- **Another alert platform or log search.** Add its MCP server in Remit, then tick it on the lead.
  Each of its reads asks you, until you let that tool run without asking.
- **A service you do not use.** Nothing to do. Every one of them is optional.
- **Leave at least one MCP server ticked.** With none, a coworker may use every server you have
  switched on.

A later version of the team replaces your edits, and Remit asks you before it does. Your notes stay.

## Give it a task

1. Start a new chat and choose the coworker by name.
2. If it asks for a folder, choose the one it may work in.
3. Say what you want, in your own words.

![Spend Reviewer at work: a new chat, a folder of card and bank exports, the question "What do we pay for that we don't need?", its steps, and an answer with a workbook and a memo.](.github/media/run.gif)

This is [Spend Reviewer](finance/spend-reviewer/manifest.md) on sample statements. The suppliers
in them are made up.

## The coworkers

The table names the tools and services each coworker asks for. `shell` means it can run commands
on your computer. Remit still asks you before anything that needs your approval, and a service
works only once you have connected it. Remit's review screen also says whether a coworker may
send messages.

<!-- coworkers: written by scripts/coworkers.py catalogue -->

### General

| Coworker | What it does | Tools | Connects to | Version | Download |
|---|---|---|---|---|---|
| [Art Director](general/art-director/manifest.md) | Turns a brief into pictures that look like your brand, and says which ones are not ready | files, todo | google_drive, notion | 1 | [art-director.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/art-director.zip) |
| [Bid Writer](general/bid-writer/manifest.md) | Turns a tender or grant call into a compliant first draft built from your own evidence | files, search, todo, data, documents | box, google_drive, notion | 1 | [bid-writer.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/bid-writer.zip) |
| [Code Archaeologist](general/code-archaeologist/manifest.md) | Explains why the code is like this, and whether it is safe to remove | code_files, git, search, shell, todo | github, gitlab | 1 | [code-archaeologist.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/code-archaeologist.zip) |
| [Continuity Editor](general/continuity-editor/manifest.md) | Remembers every detail of your story world, and catches what contradicts it | files, search, todo, data, documents | google_drive, notion | 1 | [continuity-editor.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/continuity-editor.zip) |
| [Customer Voice](general/customer-voice/manifest.md) | Reads what customers really said, counts the themes, and keeps the quotes honest | files, search, todo, data, documents | discord, hubspot, linear, zendesk | 1 | [customer-voice.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/customer-voice.zip) |
| [Data Analyst](general/data-analyst/manifest.md) | Answers a business question from the warehouse, with the query shown | files, search, todo | databricks, databricks-sql | 2 | [data-analyst.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/data-analyst.zip) |
| [Design Reviewer](general/design-reviewer/manifest.md) | Compares what shipped to what was designed, and says where they differ | files, search, todo | browser, figma | 3 | [design-reviewer.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/design-reviewer.zip) |
| [Fact Checker](general/fact-checker/manifest.md) | Checks every claim in a draft against its source before your readers do | files, search, todo, data, documents | google_drive, notion | 1 | [fact-checker.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/fact-checker.zip) |
| [Hiring Panel Assistant](general/hiring-panel/manifest.md) | Prepares a fair, structured interview, and leaves the decision to people | files, search, todo, documents | google_drive, notion | 1 | [hiring-panel.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/hiring-panel.zip) |
| [Incident Scribe](general/incident-scribe/manifest.md) | Keeps the record of a live incident so the postmortem starts from evidence | files, search, shell, todo | github, jira, slack | 4 | [incident-scribe.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/incident-scribe.zip) |
| [Market Watch](general/market-watch/manifest.md) | Watches the competitors and topics you name, and tells you only what changed | files, search, todo, documents | slack | 1 | [market-watch.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/market-watch.zip) |
| [Meeting Prep](general/meeting-prep/manifest.md) | Briefs you before each meeting, and remembers what you promised in the last one | files, search, todo, documents | attio, close, gmail, google_calendar, google_drive, hubspot, notion, outlook | 1 | [meeting-prep.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/meeting-prep.zip) |
| [Onboarding Guide](general/onboarding-guide/manifest.md) | Answers "how does this work here?" from the docs we actually have, and says when they don't | files, search, todo | backstage, confluence, github, glean, google_drive, notion, slack | 3 | [onboarding-guide.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/onboarding-guide.zip) |
| [Sparring Partner](general/sparring-partner/manifest.md) | Argues the other side, so the hard question does not come as a surprise | files, todo | none | 1 | [sparring-partner.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/sparring-partner.zip) |

### Security

| Coworker | What it does | Tools | Connects to | Version | Download |
|---|---|---|---|---|---|
| [Access Reviewer](security/access-reviewer/manifest.md) | Compares who has access with who should, and gives each manager a list they can finish | files, search, todo, data, documents | jira | 1 | [access-reviewer.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/access-reviewer.zip) |
| [AppSec Reviewer](security/appsec-reviewer/manifest.md) | Reviews a change for what an attacker can reach, and hands back the fix | code_files, git, search, shell, todo | github, gitlab | 3 | [appsec-reviewer.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/appsec-reviewer.zip) |
| [Questionnaire Responder](security/questionnaire-responder/manifest.md) | Answers customers' security questionnaires from what you can prove, and flags the rest | files, search, todo, data, documents | confluence, google_drive, notion | 1 | [questionnaire-responder.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/questionnaire-responder.zip) |
| [SecOps Cloud Worker](security/secops-cloud-worker/manifest.md) | Checks the cloud side of an alert for a SecOps Lead, from what can be reached to who touched it | shell, code_files, git, search, todo | datadog, github, splunk, wiz | 1 | [secops-cloud-worker.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/secops-cloud-worker.zip) |
| [SecOps Context Worker](security/secops-context-worker/manifest.md) | Finds whose it is, what changed and whether it was expected, for a SecOps Lead's alert | code_files, git, search, todo | datadog, github, jira, pagerduty, splunk, wiz | 1 | [secops-context-worker.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/secops-context-worker.zip) |
| [SecOps Endpoint Worker](security/secops-endpoint-worker/manifest.md) | Checks the host side of an alert for a SecOps Lead, from what ran to where else it was seen | code_files, search, todo | crowdstrike, datadog, splunk | 1 | [secops-endpoint-worker.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/secops-endpoint-worker.zip) |
| [SecOps Lead](security/secops-lead/manifest.md) | Watches your security alerts, has the real ones checked, and reports what you must decide | shell, code_files, search, todo, documents | crowdstrike, datadog, github, jira, pagerduty, splunk, wiz | 1 | [secops-lead.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/secops-lead.zip) |
| [Tabletop Facilitator](security/tabletop-facilitator/manifest.md) | Runs a pretend security incident against your real plan, and finds where it breaks | files, search, todo, documents | confluence, google_drive, notion | 1 | [tabletop-facilitator.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/tabletop-facilitator.zip) |
| [Wiz Security Analyst](security/wiz-security-analyst/manifest.md) | Turns what Wiz found into what to fix first, and who fixes it | files, search, todo | github, jira, wiz | 2 | [wiz-security-analyst.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/wiz-security-analyst.zip) |

### Finance

| Coworker | What it does | Tools | Connects to | Version | Download |
|---|---|---|---|---|---|
| [Cash Forecaster](finance/cash-forecaster/manifest.md) | Builds a thirteen-week cash forecast, then tells you how wrong the last one was | files, search, todo, data, documents | quickbooks, stripe | 1 | [cash-forecaster.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/cash-forecaster.zip) |
| [Contract Keeper](finance/contract-keeper/manifest.md) | Reads what you signed, and tells you before the notice date passes | files, search, todo, data, documents | box, docusign, dropbox, google_calendar, google_drive | 1 | [contract-keeper.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/contract-keeper.zip) |
| [Spend Reviewer](finance/spend-reviewer/manifest.md) | Finds the subscriptions, duplicates and price rises hiding in your statements | files, search, todo, data, documents | quickbooks | 1 | [spend-reviewer.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/spend-reviewer.zip) |

### Teams

| Team | What it does | Coworkers | Download |
|---|---|---|---|
| SecOps team | Watches your security alerts, checks the real ones, and reports what you must decide | SecOps Lead, SecOps Endpoint Worker, SecOps Cloud Worker, SecOps Context Worker | [secops-team.zip](https://github.com/Remit-AI-Coworker/coworkers/releases/latest/download/secops-team.zip) |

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
