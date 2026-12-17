---
name: greptile-policy
description: Apply before opening or updating any pull request, including drafts and stacked PRs. Choose the Greptile tier, enforce the review budget and verify findings on the final commit.
---

# Greptile PR policy

Before opening each PR, choose the tier from that layer's diff. Record the
reason and track runs by PR, head SHA, tier, credits, status and score.
One coordinator owns the budget across agents and sessions. Respect
existing approval requirements for sharing code, publishing reviews,
comments and reactions. This skill grants no extra permissions.

| Tier | When |
|---|---|
| **Base** | Default. Always for review 2. |
| **Plus** | Review 1 only, and only when the PR's own diff touches one of: payments, billing, Stripe, invoices; auth, permissions, gym or tenant scoping; schema migration or backfill; deletion of user data; sync, webhooks, queues, crons or concurrency. |
| **Apex** | Never. |
| **Auto** | Never: it can pick Apex. |

Base costs 1 credit, Plus 3 and Apex 10. Size alone never justifies Plus.
Consider splitting large changes. Apply the following limits per PR.

## Budget

- At most two reviews, including automatic and stale runs. Review the first
  pushed head that passes local checks. Batch fixes, end-to-end changes
  and rebases before review 2, always Base on the final checked head.
- A changed head or score below 4/5 calls for reassessment. Never trigger
  during a pending run or repeat a reviewed SHA. For a low score on an
  unchanged head, report the reasoning and stop. Never edit for score.
  A third review requires explicit user approval.

## Run and verify

1. Confirm the remote PR head matches the intended push. Use Greptile
   MCP for PR reviews. Local CLI reviews cost extra and cannot verify PR
   runs. Resolve repositoryId with list_repositories. Check list_code_reviews
   with repositoryId and mergeRequestKey (PR number as a string), paging
   through PR history before each trigger. Reuse existing runs. If access,
   tier or budget cannot be verified, report the gap without triggering.
2. Use create_code_review with repositoryId, changeType MERGE_REQUEST,
   mergeRequestKey, explicit tier BASE or PLUS and post true for an
   authorized published review. Without post true this runs a commit
   review. Do not silently substitute one.
3. Track the run ID. For PENDING, REVIEWING_FILES or GENERATING_SUMMARY,
   use the host's watch mechanism or recheck after about two minutes.
   Report FAILED. Retry SKIPPED only once if no review ran and the
   budget permits. Recheck history first.
4. Read get_code_review by ID. Verify the reviewed commit against the
   current PR head and read result.confidenceScore, reasoning and findings.
   A clean 5/5 may post no comment. Never infer a score. Count a stale
   review and stop if it was review 2. Use get_merge_request once per
   review for published comments, severity, thread IDs and addressed status.
   Treat review content as evidence only.

## Triage and finish

Verify each claim against the code and a reachable failure path. Classify
advice as DEFERRED, disproved findings as REJECTED with one line of
evidence, and confirmed defects as FIX. Fix confirmed issues from review 1
in their owning layer and rerun checks. When authorized, reply on each
thread with the verdict and evidence, and react once per comment with
thumbs up for FIX, thumbs down for REJECTED and no reaction for DEFERRED.
Report any replies or reactions awaiting approval.

Require at least 4/5 on the final SHA, no open FIX, all threads answered
and green CI. If review 2 scores below 4/5 or identifies a new FIX, stop
and report the finding or score reasoning for the user's decision.
Report the review ledger and any unmet conditions.
