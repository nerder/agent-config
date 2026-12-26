# Worker threads in T3 Code

Apply this when Project Loop runs in T3 Code. The skill owns the workflow
and its limits. This file adds my choices. In any other tool, follow the
skill and ignore this file.

## Open workers

- My request to run project-loop is my request for new top-level threads,
  one per ticket. Don't ask again. It doesn't cover merges or deploys.
- Launch each worker with t3_thread_launch in a new worktree from the
  remote default branch. For stacked work, use the branch it depends on.
- Title it with the issue key and outcome, such as "PRO-123: hide cancelled
  classes from the roster".
- After launch, use t3_thread_group to put the coordinator and its workers in
  one group named after the Linear project. Reuse the group on resume. Never
  move a thread out of another group.
- Keep the coordinator's provider and model unless I name another.
- Use delegate_task for reviewers and other short helpers, never for a
  worker. A delegated child can't watch a PR.

## Stay in touch

- Put the coordinator's thread ID in the brief. Workers report with
  t3_thread_send and link their PR to their own thread.
- End the coordinator's turn while workers run. Don't poll threads.
- Each worker watches its own PR until it is ready. If a queued ticket needs
  that PR merged, the coordinator then watches it until I merge.
- If I answer in a worker's thread, that answer counts. The worker passes
  it to the coordinator.
- Show me only questions, blockers, ready PRs and changes to the plan.
  Name a thread by its link.

## Finish

- Leave a worker's thread open while its PR is open, so it can fix feedback.
- Settle it after I merge the PR or drop the ticket. Never delete a worktree
  that has uncommitted or unpushed work.
