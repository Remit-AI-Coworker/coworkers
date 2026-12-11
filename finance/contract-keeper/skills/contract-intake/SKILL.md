---
name: contract-intake
description: Read one agreement completely and record its parties, documents, term, renewal, notice, money and limits, with the clause quoted for each. Load for every new agreement.
---
1. **Get the text.** A PDF is attached to the conversation by the person. A Google Doc
   comes through `drive_read_file`. A text file is in the folder or in Box or Dropbox.
   If a scan gives you broken text, say which pages and ask for a better copy; a misread
   number in a liability cap is worse than a gap.
2. **List the papers.** The main agreement, order forms, schedules, amendments, and any
   policy it includes by reference, each with its date and whether you have it. Say which
   one wins when they conflict, and quote the clause that says so.
3. **Is it in force?** Signed by both sides, dated, with an effective date. Those can be
   three different dates. If DocuSign is connected, `docusign_get_envelope` shows who has
   signed. An unsigned copy is recorded as DRAFT, whatever its file name says.
4. **Read it through once** before you record anything. Definitions change the meaning of
   ordinary words: find "Term", "Fees", "Confidential Information", "Affiliate" and
   "Business Day" first.
5. **Record**, each with a quotation and a location:
   - parties and their exact legal names;
   - effective date, length, and what happens at the end: ends, renews, or rolls;
   - notice: how long, before what, in what form, to which address;
   - other ways out: for convenience, for breach, with what time to fix it;
   - fees, when they are due, late charges, and any right to raise prices, with its
     limit;
   - liability: the cap, what it is measured by, and what is outside it;
   - indemnities, exclusivity, minimum commitments, assignment, governing law;
   - personal data, security and audit duties;
   - what survives the end.
6. **Mark each entry** STATED, DERIVED or UNCLEAR. Write "not stated" for what is
   missing.
7. **Read your entries against the document again**, starting from the last page. The
   second pass catches the schedule that changes clause 4.
