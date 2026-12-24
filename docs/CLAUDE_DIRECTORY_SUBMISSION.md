# Submit Claude Prompt Craft to Claude's directory

Claude Prompt Craft provides two separate plugin bundles in this repository. Each folder is intended to be submitted as its own listing, using the same brand icon and its own name, description, keywords, and README.

## Confirm directory submission access

Current Anthropic guidance says Free plans cannot submit. Pro, Max, and Ultra users can submit from their own account; Team and Enterprise submissions require an Owner (Enterprise Owners can delegate Directory permission). The portal will show whether the connected account has access.

## Plugin folders

| Listing | Plugin folder | Permanent plugin name |
| --- | --- | --- |
| App Discovery by Claude Prompt Craft | plugins/app-discovery | prompt-craft-app-discovery |
| Prompt Refiner by Claude Prompt Craft | plugins/prompt-refiner | prompt-craft-prompt-refiner |

Each folder contains a .claude-plugin/plugin.json manifest, a skills directory, skill references, an Anthropic-native eval suite, a README, and the shared SVG logo. The manifest icon field points to the bundled logo file. Both plugin manifests are currently version 0.6.5.

## Submit each plugin separately

1. Connect the GitHub account that can push to this repository. Anthropic's portal can validate a private repository, but the repository must be public before a listing goes live.
2. Open https://claude.ai/directory/manage and select Submit new.
3. Choose Plugin bundle.
4. Enter this repository: https://github.com/Vrajpatel101006/Claude-prompt-craft
5. Set Plugin path to plugins/app-discovery for App Discovery, or plugins/prompt-refiner for Prompt Refiner.
6. After PR #26 is merged, create the matching GitHub release/tag v0.6.5. Both plugin manifests are versioned 0.6.5; use the v0.6.5 tag as the tracked source instead of following main.
7. Select Validate. Fix every blocking finding, push the fixes, and validate again against the exact commit/tag you intend to submit.
8. Review the listing details and complete the data-handling and compliance questions.
9. Submit for review. Anthropic decides when the listing can be published.

Repeat the same process for the second folder. Anthropic's directory accepts one plugin folder per submission; both listings can share one repository.

## Local checks

From the repository root, run:

```bash
python scripts/validate_directory_plugins.py
claude plugin validate ./plugins/app-discovery
claude plugin validate ./plugins/prompt-refiner
```

Then run the plugin eval suites. They make real model calls and consume plan usage or API budget:

```bash
claude plugin eval ./plugins/app-discovery --trust-plugin --allow-tools Write Edit "Bash(npm install *)" "Bash(npm run build *)" "Bash(npm test *)" "WebFetch(domain:registry.npmjs.org)" --max-cost-usd 30
claude plugin eval ./plugins/prompt-refiner --trust-plugin --max-cost-usd 10
```

These suites compare each plugin against a no-plugin baseline. Inspect the reports, especially App Discovery's task-manager build quality and Prompt Refiner's no-trigger case, before submitting. Claude Code v2.1.269 or later is required for `claude plugin eval`. On Windows, run shell-granting App Discovery evals under WSL2; native Windows does not provide the sandbox backend required for Bash grants. On Linux, install the sandbox prerequisites documented by Claude Code.

The local validator checks manifests, icon paths, README content, skill/reference synchronization, and required eval cases. The directory portal performs additional validation and a security scan; local success does not guarantee directory approval.

## Existing distribution remains unchanged

The original .claude/skills folders, install scripts, and separate Claude chat ZIP release workflow remain the source for existing installation methods. The new plugins folders are independent directory-ready bundles and preserve original skill content apart from Claude Code-only frontmatter switches removed from the cross-surface Agent Skill package.
