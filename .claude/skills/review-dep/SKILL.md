---
name: review-dep
description: Review a Dependabot dependency upgrade PR and decide whether to merge or skip
disable-model-invocation: true
---

Review dependency upgrade PR: $ARGUMENTS

1. Use `gh pr view $ARGUMENTS` to get the PR title and details
2. Parse the package name, old version, and new version from the title
3. Look up the official changelog or release notes between the old and new version
4. Identify any breaking changes, deprecations, or behaviour changes
5. Search the codebase for current usage of the affected APIs or features
6. Conclude with a clear **go** or **stop** recommendation and the reason
