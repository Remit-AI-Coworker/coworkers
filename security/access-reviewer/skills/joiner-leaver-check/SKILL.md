---
name: joiner-leaver-check
description: Match every account to a person, and find leavers with access, unowned accounts, movers who kept old access, and shared logins. Load after the exports are proved.
---
Run these in order. Each is one query, and each result keeps its rows.

1. **Matched.** Join accounts to staff on the exact key. Report the share that matched in
   each system. Below about nine in ten, the key is wrong, so fix it before going on.
2. **Leavers who can still sign in.** Leaving date in the past, and the account is active.
   Show days since leaving, the system, the access level and the last sign-in.
   - A sign-in AFTER the leaving date goes to the top of everything. Tell the person
     immediately and do not wait for the report. It may be a mailbox rule, an automated
     job or a late handover. It may also be an incident, and they need to decide. You do
     not investigate it further from a spreadsheet.
3. **Nobody's accounts.** Active, and matched to no one. Sort them by what they look like:
   service account, supplier, test, former alias, unknown. "Looks like a service account"
   is a guess, so put a question mark on it.
4. **Movers.** People whose role or team changed in the period and who still hold access
   from before. Use only a role or team field that is really there.
5. **Shared logins.** Names such as admin, finance or frontdesk, or one account used by
   several people. Each needs an owner and a reason.
6. **Service accounts.** Each needs a named owner who still works here, and a purpose. An
   owner who left is a finding.
7. **Dormant.** No sign-in for 90 days, or the organisation's own limit. "Never signed in"
   and "no data on sign-in" are different, so check which one a blank means in this
   system.

Contractors leave without appearing in a staff list. List every active contractor with an
end date that is past or empty, and send those to whoever hired them.
