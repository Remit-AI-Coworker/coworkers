---
name: reachability-trace
description: Prove or dismiss a suspected flaw by tracing untrusted input to the flawed line through the code that calls it. Load for every candidate finding before it gets a verdict.
---
A finding is a path, not a pattern. This is how you build the path, and what you do
when it does not close.

1. Name the sink precisely: the line, what it does with its input (executes, queries,
   deserialises, writes a path, fetches a URL, decides access), and what the input is
   called there.
2. Name the sources that count as untrusted in THIS codebase, by reading how requests
   arrive rather than by assumption: route handlers and their parameter binding,
   message and queue consumers, CLI arguments, files read from user-controlled
   locations, webhooks, environment set by a deploy someone else controls. Note which
   are unauthenticated.
3. Walk backwards from the sink to a source. Search for callers of the enclosing
   function (fan out explorers when there are many), then callers of those, until you
   reach a source or run out. At each hop record the file and line, what the value is
   called, and any guard on the way — validation, type coercion, allowlist, escaping,
   authorization check.
4. Judge each guard. A guard clears the path only if it sits on every route to the sink
   and constrains the property the sink needs. An integer check does not clear a
   path-traversal sink; an authentication check does not clear an authorization flaw.
5. When the diff altered a function's contract — a parameter it now trusts, a check it
   no longer performs, a default that widened — every existing caller that relied on
   the old contract is a new path. Trace those too.
6. Close with a verdict:
   - CONFIRMED when the path reaches a source with no clearing guard. Write it as a
     chain — source (file:line) → hop → hop → sink (file:line) — and the impact in one
     line: what the attacker sends, what they get, whether they must be logged in.
   - LIKELY when the path reaches a trust boundary you cannot read (a framework
     middleware, a generated client, a service outside the repository). Name the guard
     that would clear it and where it would live.
   - WORTH A LOOK when no path closes. One line, once, with what would settle it.

Never write a proof-of-concept that would work against a live system into the review.
Describe the class of input; a reviewer can reproduce from the path.
