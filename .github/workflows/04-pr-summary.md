---
# LEVEL 4 - pull request trigger, filters and a GitHub toolset.
# NEW: on.pull_request (types, branches), on.skip-bots, top-level if, tools.github.toolsets
# Fork pull requests are blocked by default (on.pull_request.forks).
description: Summarizes each pull request for reviewers.
# Run for new, updated, or ready-for-review PRs targeting main or demo.
on:
  pull_request:
    types: [opened, synchronize, ready_for_review]
    branches: [main, demo]
  skip-bots: ["dependabot[bot]"]
# Do not summarize draft PRs.
if: ${{ github.event.pull_request.draft == false }}
# Allow repository and PR reads plus Copilot inference.
permissions:
  contents: read
  pull-requests: read
  copilot-requests: write
engine: copilot
# Limit agent execution time to eight minutes.
timeout-minutes: 8
# Disable checkout, shell, CLI proxy, and editing for the agent.
checkout: false
tools:
  bash: false
  cli-proxy: false
  edit: false
  github:
    # Use the workflow token and expose only PR reads from public repositories.
    github-token: ${{ secrets.GITHUB_TOKEN }}
    # PR diffs and file lists have none integrity and can contain untrusted input.
    # This disables the default public-repository integrity filter for this tool.
    min-integrity: none
    allowed-repos: public
    toolsets: [pull_requests]
    allowed: [pull_request_read]
# Safe outputs can publish agent-generated content; review this risk when
# allowing untrusted PR content through the integrity filter.
safe-outputs:
  add-comment:
    # Post at most one comment and hide older comments from this workflow.
    max: 1
    hide-older-comments: true
---

# Pull request summary

Read the pull request: title, description, changed files and diff.

Post one comment with these parts:

**What changed** - two or three bullets, one per behavior change, not one per file.

**Risk** - one of `low`, `medium`, `high`, with one sentence of reason.
- high: services/, geocode/weather service, workflows, or requirements.txt changed
- medium: routes/ or tests/ changed
- low: otherwise

**Tests** - did the pull request add or change anything under `tests/`? If it changes
`routes/` or `services/` and adds no test, say so.

Stay under 150 words. Do not approve or request changes.
