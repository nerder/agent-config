---
name: catch-up
description: Get back into one old thread, or close it out if the work is no longer needed. Use when the user says "catch up" or "catch me up".
---

# Catch Up

Work on this thread only. This skill grants no permissions. If the user says
"read-only", do step 1, then give the summary without changing anything.

## 1. Check if the work is still needed

Read `~/.agents/preferences/linear.md`. Find the ticket from the thread, branch
or PR. If there is none, say so and continue with GitHub. Then check live state:

- Linear: status, assignee, comments, blockers, duplicates, Away log, and
  project decisions made since the thread went quiet.
- GitHub: our PR, its checks and reviews, and any teammate PR for the same work.
- Code: does the problem still exist on the latest default branch?

Choose **DROP** only on clear evidence. Otherwise choose **CONTINUE**. If Linear
and GitHub disagree, report it rather than picking one.

## 2A. Drop

1. Show the evidence and the exact list of proposed actions: PRs to close,
   GitHub comments with their text, and ticket status changes. Ask once.
2. Do only what was approved. Never close or merge a teammate's PR.
   Start GitHub comments with "🤖 <model> on behalf of <user>".
3. Stop resources this thread started, only by recorded ID. Leave shared data
   and uncommitted edits alone. Unwatch the PR.
4. Settle the T3 Code thread if everything succeeded. Otherwise leave it open
   and report what failed.

## 2B. Continue

1. Check whether the approach still fits the current code and decisions.
   If not, stop before pushing and propose the smallest rewrite.
2. If the branch is behind and is ours, unshared and unprotected, rebase it,
   compare with `git range-diff` and run focused checks. If they pass, push
   without asking, using `--force-with-lease` against the pre-rebase head SHA.
   An existing review is no reason to ask. If the branch is shared, ask first.
   Never touch uncommitted edits.
3. Do not start the remaining work. When the user says to go on, use `ship`.

## 3. Record and summarise

If something material changed, add one short comment to the ticket. Follow
`linear-conventions` for PRO tickets.

Reply in plain English, readable in 15 seconds:

- **Needs you:** unanswered questions, if any
- **What this is:** the problem and why it still matters
- **Where it's at:** ticket and PR links, state, checks and reviews
- **What's left:** at most three items
- **Next step:** one recommendation
