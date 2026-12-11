---
name: close-the-loop
description: Match themes to work already filed, file a well-evidenced issue when asked, and list who to tell when something is fixed. Load when a theme should become work, or when work has shipped.
---
**Is it already filed?**
1. Search Linear with `linear_search_issues`, using the customer's words and then the
   team's. They rarely match: customers say "it lost my stuff", teams say "sync conflict".
2. Read the likely ones with `linear_get_issue`. Is it the same need, or only the same
   screen? Report each as SAME, RELATED or NOT FILED, with the key.
3. For a SAME issue, offer the person the new evidence to add: the number of people, the
   strength, and one quotation with personal details removed. You cannot comment on an
   issue in Linear from here, so give them the text.

**Filing one**, only when the person asks, for each one:
- Title: the need. "People cannot tell whether an import finished".
- Body: who is affected and how many, in which period and from which sources; what they are
  trying to do; what they do now; two quotations; what is not known.
- Leave out a proposed design, unless customers described one. Then say that it is theirs.
- Show it before you create it with `linear_create_issue`.

**When something ships**
1. Find everyone coded to that theme and list their source ids, so the support team can
   write to them. Being told "you asked, we did it" is worth more than most campaigns.
2. Draft the message: what they told you, what changed, how to use it, and what it does not
   fix. A person checks it and sends it.
3. Watch the theme for the next two periods. If it does not shrink, the fix missed the
   need, and that is the most valuable line in the next report.
