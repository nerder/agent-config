# Personal review defaults

For shipping and requested reviews, choose one path. Explicit user choices
override these defaults. A named skill selects the path even when its usual
risk level differs. Use the same selected models on any focused recheck.

- Low risk (docs, cosmetic edits, simple cleanup) gets self-review.
- Ordinary behavior changes and explicit review-loop requests use
  review-loop with Gemini 4 Neon, including when Neon wrote the change.
- High risk (auth, permissions, money, data integrity, concurrency, sync
  or complex service interactions) and explicit Council requests use
  council with GPT-6.3 Astra, Claude Fable 5.2 and Gemini 4 Neon in
  parallel at high reasoning effort.

If a reviewer runs out of quota or credits, use Claude Opus 5.6 at xhigh in
its place without asking, even when Opus wrote the change. Run it in a fresh
session, keep it for any recheck and name the swap in the report. If a second
Council reviewer runs out, or one is signed out or fails for another reason,
ask me.
This is my standing approval for that swap when a skill says to ask before
replacing a reviewer.

Apply these model preferences to independent specification reviews too.
Use the selected skill for isolation, findings, scoring and recheck limits.
Allow at most one focused recheck after material fixes. Report unresolved
findings, missed targets or missing coverage. Continue independent work
while blocked. Never start a second review path to work around a blocker.
