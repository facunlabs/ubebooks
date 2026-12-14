---
name: review-all-deps
description: Review every open dependency-upgrade PR (Dependabot/Renovate) and post a go/stop finding as a comment on each PR. Use when the user says "review all deps", "review all dependencies", or asks to review the open dependency PRs. This is the multi-PR, comment-on-PR version of the review-dep skill.
---

Review every open dependency upgrade PR, and post the verdict as a comment on each one.

## Steps

1. List open dependency PRs:
   `gh pr list --state open --limit 100 --json number,title,headRefName,author,url`
   Keep only PRs opened by a bot (`author.login` of `app/dependabot`, `dependabot[bot]`, `app/renovate`, `renovate[bot]`) or whose title looks like a bump (`Bump X from A to B`, `chore(deps): update X`, `Update X to vN`).
   If none match, report that there are no open dependency PRs and stop.

2. For each matching PR, run the same review as the `review-dep` skill:
   a. `gh pr view <number>` for the title, body, and file changes
   b. Parse the package name, old version, and new version from the title
   c. Look up the official changelog or release notes for the range old → new
   d. Identify breaking changes, deprecations, or behaviour changes
   e. Search this codebase for current usage of the affected APIs or features
   f. Decide **go** (safe to merge) or **stop** (needs a human / more work), with the reason

3. Post the finding as a comment on that PR:
   `gh pr comment <number> --body "<finding>"`
   Body format:
   - First line: `**Dependency review: go**` or `**Dependency review: stop**`
   - Then 2–5 bullets covering: notable changes in the range, whether/where this repo uses the affected APIs, and the residual risk
   - Last line: `_Automated review by Claude Code — not a replacement for CI._`
   Post exactly one comment per PR. Do **not** approve, merge, close, label, or push to any PR.

4. After every PR is processed, print a summary table to the user: PR #, package, old → new, verdict, one-line reason.

## Notes

- Codebase access is read-only: do not edit files, check out branches, or run installs.
- If no authoritative changelog can be found for the range, say so in the comment and default the verdict to **stop**.
- Each run posts a new comment; do not try to find and edit a previous one.
- `gh pr comment` will prompt for permission per PR unless the user has allowlisted it — that is expected.
