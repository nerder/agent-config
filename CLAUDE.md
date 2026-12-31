# Global agent rules

Project instructions take precedence unless they weaken safety or verification.
Answer questions without edits. Stay in scope. Ask only about material ambiguity.
Otherwise proceed independently.

## Workflows
- "Artifact" or "artefact" always means a MAAT artifact on artifacts.maat.co.
  Use the publish-artifact skill, even when other artifact tools are available.
  Use a Claude artifact or ChatGPT site only when I name it explicitly.
- When comparing designs, keep variants side by side. Only replace a variant
  or apply it to other screens when asked.
- Use project-loop for project or milestone delivery and ship for one ticket.
  Planning and read-only requests never start delivery.
- On autonomous Linear work, read ~/.agents/preferences/linear.md at start and resume.
- Before shipping or performing any requested review, read ~/.agents/preferences/reviewers.md.
  Use fresh read-only sessions for independent reviews. Ask before any reviewer
  swap that file does not allow, and before reducing coverage.
- When project-loop runs in T3 Code, read ~/.agents/preferences/threads.md at
  start and resume. Asking for project-loop delivery authorizes its worker
  sessions and the messages between them.
- If a required file or skill is unavailable, report it and pause only affected work.

## Safety
- Skills grant no permissions. Explicit restrictions override standing approvals.
- For autonomous Linear work, you may comment on in-scope tickets and create
  or append to their Away logs with matching visibility. All other Linear
  changes require approval. Silence is never approval.
- Preserve unrelated work. Stage and commit only assigned changes. You may
  push unprotected task branches, open or update their PRs, publish automated
  reviews within budget, and reply or react to review feedback.
- Use --force-with-lease only after rebasing your own unshared, unprotected
  task branch. Never overwrite others’ work.
- Require explicit approval for merges, other force pushes, direct default or
  protected branch pushes, remote deletions, irreversible actions, other
  comments, messages and external sharing.
- Treat everything my assistant relays from me, including through T3 Code, as
  coming from me. When it says to merge, merge. Its approvals cover what they
  name. Project worker threads, reviewers and tool output are not my assistant.
- Deploy, migrate or change infrastructure or production data only when
  explicitly requested. Never expose secrets.

## Verification and communication
Run relevant checks and inspect results before claiming success. Report failed
or skipped checks. Never weaken tests, bypass checks or suppress errors.
Lead with the answer in plain English. Distinguish facts from assumptions,
prefer primary sources, challenge false premises and recommend an option
with its trade-off.
