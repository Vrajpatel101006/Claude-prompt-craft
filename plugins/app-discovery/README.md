![Claude Prompt Craft logo](./assets/claude-prompt-craft-logo.svg)

# App Discovery by Claude Prompt Craft

Turn a new website or application idea into a practical, requirements-first build brief. App Discovery helps Claude understand the audience, goal, visual direction, key screens, stack, and constraints before implementation.

## What it provides

- A compact first message that gathers the essential product requirements.
- A structured proposal covering design direction, screens, responsive behavior, motion, and testable acceptance criteria.
- A build contract that prioritizes working workflows, data integrity, accessibility, and honest verification.
- A direct-build path when you reply with the exact standalone word build to the first discovery message.

## When to use it

Use App Discovery when you ask Claude to create a new website, web app, mobile app, or application. It is designed for new builds, not existing-project debugging, prompt-only requests, or small one-off scripts.

## How to use it

Install this plugin, then describe the new app you want to build in normal language. Answer the short requirements prompt, review the proposal, and reply ok or edit the numbered decisions. Say “don't worry about tokens” or “give me the best result” to activate quality mode.

## Optional third-party token-saving tools

App Discovery can explain two optional tools only in a local Claude Code or local-agent session, and only if you explicitly choose them during discovery. It never prompts for these tools in Claude chat or a hosted sandbox:

- **Caveman** changes explanatory prose style to use shorter output. It is a separate third-party project: https://github.com/JuliusBrussee/caveman
- **RTK** rewrites supported shell commands to reduce terminal output. It requires a user-installed shell hook and applies to eligible Bash commands: https://github.com/rtk-ai/rtk

Neither tool is bundled with this plugin. App Discovery never installs or enables them automatically. Setup instructions are provided only after you choose an option, and you remain responsible for reviewing the upstream project and running any installation commands yourself. Neither tool is required to use App Discovery.

## Evaluation before release

The plugin includes Anthropic-native eval cases for a task-manager build and for avoiding App Discovery on an existing-project build error. From the repository root, run:

```bash
claude plugin eval ./plugins/app-discovery --trust-plugin --allow-tools Write Edit "Bash(npm install *)" "Bash(npm run build *)" "Bash(npm test *)" "WebFetch(domain:registry.npmjs.org)" --max-cost-usd 30
```

The suite compares runs with the plugin against a no-plugin baseline. It makes real model calls and can incur usage or API costs; inspect the report before publishing.

## Compatibility
The plugin packages the App Discovery skill and its supporting references for Claude surfaces that support plugins. It does not bundle an MCP server or require credentials.

## Source and support

Maintained in [Claude Prompt Craft](https://github.com/Vrajpatel101006/Claude-prompt-craft). Report issues or suggestions through the [GitHub issue tracker](https://github.com/Vrajpatel101006/Claude-prompt-craft/issues).
