# Repository Setup for Agentic Workflows

Follow to configure a repository for **GitHub Agentic Workflows (gh-aw)**.

## Your Task

Configure this repository to use agentic workflows by:

## Step 1: Install GitHub CLI

Refer https://cli.github.com/


## Step 2: Install gh-aw CLI Extension

Run the installation script from the main branch of the gh-aw repository:

```bash
curl -sL https://raw.githubusercontent.com/github/gh-aw/main/install-gh-aw.sh | bash
```

**What this does**: Downloads and installs the gh-aw binary to `~/.local/share/gh/extensions/gh-aw/`

**Verify installation**:

```bash
gh aw version
```

## Step 2: Initialize Repository for Agentic Workflows

Run the initialization command:

```bash
gh aw init
```

**What this does**:

- Configures `.gitattributes` to mark `.lock.yml` files as generated
- Creates `.github/skills/agentic-workflows/SKILL.md` as the dispatcher skill for AI workflows
- Removes the legacy `.github/agents/agentic-workflows.md` and `.github/agents/agentic-workflows.agent.md` files if no workflows reference them
- Configures VSCode settings in `.vscode/settings.json`

If the user also wants GitHub Copilot MCP integration, run `gh aw init --engine copilot` instead. This also creates `.github/mcp.json` and `.github/workflows/copilot-setup-steps.yml`. You don't need to configure secrets as part of initial setup.

## Step 3: Review Changes

Review the added, updated, and removed files:

```bash
git status
```

Check for the setup files:

- `.github/skills/agentic-workflows/SKILL.md`

Commit the initialization changes:

```bash
git add .
git commit -m "Initialize repository for GitHub Agentic Workflows"
git push
```

If there is branch protection on the default branch, create a pull request instead and report the link to the pull request.


## What's Next?

After successful initialization, the user can:

- **Add workflows from repos**: `gh aw add githubnext/agentics`
- **Create new workflows**: `gh aw new <workflow-name>` or use the `agentic-workflows` skill
- **Use the AI skill**: Invoke the `agentic-workflows` skill in GitHub Copilot Chat
- **Read documentation**: Visit `https://github.github.com/gh-aw/`

## Docs index

- **Installation script**: `https://raw.githubusercontent.com/github/gh-aw/main/install-gh-aw.sh`
- **Documentation**: `https://github.github.com/gh-aw/`
- **Repository**: `https://github.com/github/gh-aw`
- **GitHub Agentic Workflows Gallery**: `https://github.github.com/gh-aw/gallery/`
- **More Examples - The Agentics**: `https://github.com/githubnext/agentics`

- **Frontmatter (summary)**: https://github.github.com/gh-aw/reference/frontmatter/ — The frontmatter (YAML configuration section between --- markers) of GitHub Agentic Workflows includes the triggers, permissions, AI engines (which AI model/provider to use), and workflow settings.
- **Frontmatter (every field)**: https://github.github.com/gh-aw/reference/frontmatter-full/
- **Safe outputs**: https://github.github.com/gh-aw/reference/safe-outputs/ — covers dispatch-workflow, add-comment, add-labels and submit-pull-request-review.
- **Safe outputs for pull requests**: https://github.github.com/gh-aw/reference/safe-outputs-pull-requests/ — covers create-pull-request and push-to-pull-request-branch, which are the guessed parts in ai-implementer.md.
- **FAQ**: https://github.github.com/gh-aw/reference/faq/
- **GitHub Docs, creating agentic workflows**: https://docs.github.com/en/copilot/how-tos/github-agentic-workflows/creating-github-agentic-workflows
- **Triggers**: https://github.github.com/gh-aw/reference/triggers/

- **Every key (summary)**: [link](https://github.github.com/gh-aw/reference/frontmatter/)
- **Every key (generated, long)**: [link](https://github.github.com/gh-aw/reference/frontmatter-full/)
- **Triggers (on)**: [link](https://github.github.com/gh-aw/reference/triggers/)
- **Permissions**: [link](https://github.github.com/gh-aw/reference/permissions/)
- **Engines**: [link](https://github.github.com/gh-aw/reference/engines/) (per engine: /copilot/, /claude/, /codex/, /pi/)
- **Model routing and aliases**: [model routing](https://github.github.com/gh-aw/reference/model-routing/) and [model tables](https://github.github.com/gh-aw/reference/model-tables/)
- **Tools**: [tools](https://github.github.com/gh-aw/reference/tools/) and [GitHub tools](https://github.github.com/gh-aw/reference/github-tools/)
- **Network**: [network](https://github.github.com/gh-aw/reference/network/) and [network configuration](https://github.github.com/gh-aw/guides/network-configuration/)
- **Safe outputs**: [safe outputs](https://github.github.com/gh-aw/reference/safe-outputs/) and [safe outputs for pull requests](https://github.github.com/gh-aw/reference/safe-outputs-pull-requests/)
- **Threat detection**: [link](https://github.github.com/gh-aw/reference/threat-detection/)
- **Architecture and security model**: [link](https://github.github.com/gh-aw/introduction/architecture/)
- **CLI**: [link](https://github.github.com/gh-aw/setup/cli/)
- **Terms**: [link](https://github.github.com/gh-aw/reference/glossary/)
- **GitHub Copilot Cookbook**: [text](https://docs.github.com/en/copilot/tutorials/copilot-cookbook)