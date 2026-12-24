# Submit Claude Prompt Craft to Claude's directory

Claude Prompt Craft provides two separate plugin bundles in this repository. Each folder is intended to be submitted as its own listing, using the same brand icon and its own name, description, keywords, and README.

## Plugin folders

| Listing | Plugin folder | Permanent plugin name |
| --- | --- | --- |
| App Discovery by Claude Prompt Craft | plugins/app-discovery | prompt-craft-app-discovery |
| Prompt Refiner by Claude Prompt Craft | plugins/prompt-refiner | prompt-craft-prompt-refiner |

Each folder contains a .claude-plugin/plugin.json manifest, a skills directory, skill references, a README, and the shared SVG logo. The manifest icon field points to the bundled logo file.

## Submit each plugin separately

1. Push the repository to GitHub and keep it public before the listing goes live.
2. Connect the GitHub account that can access this repository in Claude.
3. Open https://claude.ai/directory/manage and select Submit new.
4. Choose Plugin bundle.
5. Enter this repository: https://github.com/Vrajpatel101006/Claude-prompt-craft
6. Set Plugin path to plugins/app-discovery for App Discovery, or plugins/prompt-refiner for Prompt Refiner.
7. Leave the branch empty to follow the default branch, or choose a tag to pin a specific version.
8. Select Validate. Fix every blocking finding, push the changes, and validate again.
9. Review the listing details and complete the data-handling and compliance questions.
10. Submit for review. Anthropic decides when the listing can be published.

Repeat the same process for the second folder. Anthropic's directory accepts one plugin folder per submission; both listings can share one repository.

## Local checks

From the repository root, run: python scripts/validate_directory_plugins.py
If Claude Code CLI is installed, also run claude plugin validate ./plugins/app-discovery and claude plugin validate ./plugins/prompt-refiner.

The local validator checks both manifests, icon paths, READMEs, skill files, and reference copies. The directory portal performs additional validation and a security scan; passing local checks does not guarantee directory approval.

## Existing distribution remains unchanged

The original .claude/skills folders, install scripts, and separate Claude chat ZIP release workflow remain the source for existing installation methods. The new plugins folders are independent directory-ready bundles and preserve original skill content apart from Claude Code-only frontmatter switches removed from the cross-surface Agent Skill package.
