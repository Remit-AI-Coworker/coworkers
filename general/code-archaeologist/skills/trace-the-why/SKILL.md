---
name: trace-the-why
description: Follow a piece of code back through reformatting, moves and renames to the change that introduced it, then to the discussion behind that change. Load for any "why is this here" question.
---
1. **Fix the target.** The exact lines, the branch, and the question being asked. "Why is
   this here" and "why is it done this way" lead to different commits. Check that the
   history is all there: `git rev-parse --is-shallow-repository` should say false.
2. **Find who last changed the lines, ignoring noise.**
   `git blame -w -C -C -L <from>,<to> -- <file>` skips changes in spacing and follows
   lines copied from other files.
3. **Step back past cosmetic commits.** Read the commit with `git show <hash>`. Did it
   change what the code does, or only how it looks or where it lives? Signs of the second:
   hundreds of files in one commit, or a message such as "format", "lint" or "move". Blame
   again from its parent, `git blame <hash>^ -- <file>`, and note that you stepped over
   it.
4. **Search for the arrival.** `git log -S'<distinctive text>' --oneline` lists the commits
   where that text appeared or went away, across every file. The oldest one is usually the
   birth. `git log --follow -- <file>` carries on through a rename. If the block was
   copied, the original may have been fixed since, and this copy not.
5. **Read the meaning commit.** It is the first one where the behaviour in question
   exists. Read all of it. The test added beside the code often states the reason better
   than the message.
6. **Find the discussion.** Take the number in the merge message and read it:
   `github_get_issue` reads pull requests and issues, and on GitLab it is
   `gitlab_get_merge_request` and `gitlab_get_issue`. They return the description and not
   the comments. When the reason was probably argued out in the comments, give the person
   the number and ask them to paste the part that matters. With no number, search by a
   distinctive phrase from the message.
7. **Look around it in time.** The commits just before and after in the same area. A
   revert, an urgent release or a version bump two days earlier is often the reason.
8. **Write the trail**: each step with a short hash, a date, one line on what it shows,
   and a quotation where words matter. Then tag the conclusion RECORDED, INFERRED or LOST.

Stop when a further step would not change the answer, and say where you stopped.
