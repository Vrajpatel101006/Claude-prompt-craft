![Claude Prompt Craft logo](./assets/claude-prompt-craft-logo.svg)

# Prompt Refiner by Claude Prompt Craft

Turn a prompt you explicitly want improved into a clear, actionable instruction set for Claude, Claude Code, or another AI system. Prompt Refiner strengthens context, constraints, output expectations, and verification while preserving the goal and intent of your original request.

## What it provides

- Clarifies the requested outcome, scope, context, constraints, and success criteria.
- Adds practical implementation and verification guidance when the task needs it.
- Preserves user decisions and avoids unnecessary tools, planning, or architecture.
- Supports prompt-only output when you want the refined prompt without running it.

## When to use it

Invoke Prompt Refiner when you explicitly ask Claude to refine, improve, optimize, or rewrite a prompt. It is not intended to change ordinary task requests automatically.

## How to use it

Install this plugin, then ask Claude to refine a prompt. You can request a prompt-only result or ask Claude to refine the prompt and then carry out the task. The skill includes focused references for application building, UI work, prompt structure, and GitHub agent safety.

## Invocation and evaluation

Prompt Refiner is intended for explicit requests to improve or rewrite a prompt, not ordinary writing or implementation requests. Its cross-surface plugin copy uses standard Agent Skills frontmatter, so this intent is expressed in its narrow description rather than relying on Claude Code-only `disable-model-invocation` metadata. The included Anthropic-native eval suite tests both an explicit refinement request and an ordinary email request that must not invoke the skill.

From the repository root, run:

```bash
claude plugin eval ./plugins/prompt-refiner --trust-plugin --max-cost-usd 10
```

Inspect the with-plugin and no-plugin results before publishing. Eval runs use real model calls and may incur usage or API costs.

## Compatibility
The plugin packages the Prompt Refiner skill and its supporting references for Claude surfaces that support plugins. It does not bundle an MCP server or require credentials.

## Source and support

Maintained in [Claude Prompt Craft](https://github.com/Vrajpatel101006/Claude-prompt-craft). Report issues or suggestions through the [GitHub issue tracker](https://github.com/Vrajpatel101006/Claude-prompt-craft/issues).
