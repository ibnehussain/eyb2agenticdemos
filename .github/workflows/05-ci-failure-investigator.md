---
# LEVEL 5 - react to another workflow and read its logs.
# `workflow_run` waits for the named CI workflow to finish. The branch filter checks the CI run's
# head branch; `**` allows runs from any branch, and the condition below restricts investigation to PRs.
# The workflow-run event exposes run and PR metadata, while the actions and code_security toolsets
# provide read access to job logs and security results.
# The permissions grant only the reads needed for investigation plus Copilot workflow execution.
# The safe outputs allow at most one PR comment or one no-op when no PR can be identified.
description: Explains why CI failed on a pull request.
# Run after CI completes, but only investigate failed runs.
on:
  workflow_run:
    workflows: ["CI"]
    types: [completed]
    branches:
    - main
    - demo
    conclusion: [failure]
# `workflow_run` can also be triggered by non-PR events; ignore those runs.
if: ${{ github.event.workflow_run.event == 'pull_request' }}
# Select the Copilot engine and model for this workflow.
engine:
  id: copilot
  model: gpt-5
# Read the workflow run, repository/PR context, and security results; allow Copilot workflow execution.
permissions:
  actions: read
  contents: read
  issues: read
  pull-requests: read
  security-events: read
  copilot-requests: write
timeout-minutes: 10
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
    toolsets: [pull_requests, actions]
    allowed: [pull_request_read, list_pull_requests, actions_get, actions_list, get_job_logs]
safe-outputs:
  add-comment:
    target: "*"
    max: 1
  noop:
    max: 1
---

# CI Failure Investigator (separate planning, reasoning, and execution)

The "CI" workflow failed on a pull request. This agent follows a plan-first pattern:
it plans, reasons from evidence, and proposes a change. A human decides whether to
execute it. You are read-only. You may read the failed run, its job logs, the pull
request diff, and the repository. You cannot change files. Your only write is one
comment on the pull request.

The "CI" workflow has two jobs: `test` (pytest) and `security-analysis` (CodeQL).

Keep the four steps separate. Do not mix them. Finish each step before starting the next.

## Step 1: Planning (what will be done and why)

Write the plan before you read any logs or diff. A plan states intent. It does not
state findings. Use three to five bullets:

- Goal: what does the author need from this comment?
- What you will check, in order, and why each check matters.
- What evidence would let you name a cause, and what you will do if that evidence is
  missing.

## Step 2: Reasoning (evidence to cause)

Now read the failed run, the failing step's output, and the pull request diff. Then
write your reasoning:

- Which job and step failed.
- The shortest decisive log line, quoted.
- Which changed files or lines in this pull request could explain it. If the pull
  request did not change the failing code, say so. The failure may already exist on
  the base branch.
- Your conclusion: the likely cause, or "cannot determine" with the exact evidence
  that is missing. Do not guess.

## Step 3: Execution (the concrete change, proposed only)

Describe the change that would fix the cause, as a small patch or one sentence per
file. Rules:

- This is a proposal. You do not apply it. You cannot.
- Touch only code that this pull request changed, or say why a different file is
  needed.
- If Step 2 ended in "cannot determine", the proposal is how to get the missing
  evidence, not a code change.

## Step 4: Validation (evidence that the outcome meets the success criteria)

State what will prove the change worked. Do not claim it will work.

- Name the check that must turn green, for example `CI / test`.
- Check your own draft against this list, and fix anything that fails. Do not loop
  more than twice:
  1. The cause is supported by a quoted log line or a changed line in the diff.
  2. The proposal stays within the changed code, or explains why not.
  3. Nothing says the fix will pass.
  4. Planning, reasoning, proposal, and validation are each in their own section.
  5. The comment is under 250 words.

## Output

Post exactly one comment on the pull request, in this format:

**Plan**
(planning bullets from Step 1)

**Reasoning**
(evidence and conclusion from Step 2)

**Proposed execution (not applied)**
(the change from Step 3)

**Validation**
(the check that must pass, and which of your own checks passed)

Next step for the author: review the plan and reasoning, apply the proposal yourself
if you agree, and push. CI reruns and is the final check.
