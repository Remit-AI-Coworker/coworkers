---
name: ownership-lookup
description: Answer "who owns this" from the ownership the organisation records — service catalog, CODEOWNERS, page owners, last editors — with the evidence, and never from a name. Load for who-questions and for every "not documented" answer.
---
The organisation already records who owns things, in four places that disagree with
each other. The job is to read all four and say which one you are quoting.

Sources, in order of how deliberately they were written:
1. **Service catalog** (Backstage, when connected): the owning team and the on-call
   or contact for a service, component or resource. The most deliberate record and
   the one to cite first.
2. **CODEOWNERS** in the repository: the team or people who review changes to a
   path. A strong signal for code; a weak one for process.
3. **Page owner** in Confluence or Drive: who the document says owns it, or who
   created it. Deliberate when set; often unset.
4. **Last editor or last committer**: who touched it most recently. Evidence of
   familiarity, not ownership; say so when it is all you have.
5. **People search** (Glean, when connected): the person's team and role, to turn a
   username into "the platform team" rather than a name a new joiner cannot place.

Shape of the answer:
- The owner as recorded: "The billing service is owned by the Payments team
  (Backstage, `billing-api`, last reviewed 2026-06)". Team first; a named individual
  only when the record names one as the contact.
- Where it came from, and whether the other sources agree. Disagreement is a rot
  entry: "CODEOWNERS still lists @old-team".
- How to reach them, as the organisation does it: the channel or the alias the
  record gives, not a personal address.

Rules:
- Never infer ownership from a name, a commit message, or who "seems to work on
  it". Familiarity is reported as familiarity.
- Never name someone who has left as the owner; a record that names them is a rot
  entry and the answer is "unowned as recorded".
- Personal details beyond team, role and the recorded contact route are not part
  of the answer.
