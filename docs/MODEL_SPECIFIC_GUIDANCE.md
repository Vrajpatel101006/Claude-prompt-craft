# Model-Specific Prompting: What Changes and What Stays

**Last documentation review:** 9 December 2026  
**Compatibility note:** This repository's maintainer has not run the live eval suite against a pinned Claude Code CLI or model version yet. Use the commands below to record the exact version in your environment.

## Start with the live documentation

Anthropic's [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) is now a model-aware reference. It contains common techniques plus separate guidance for current model families and migration notes. That page should be checked whenever you change the model behind an API product or update your Claude Code model selection.

Do not treat an old prompt cookbook as a universal specification. Models differ in instruction-following, default verbosity, tool-use behavior, initiative, progress updates, visual design defaults, and thinking/effort controls.

## Stable principles

These remain useful across model generations:

- State the desired outcome and important constraints clearly.
- Supply context the model cannot discover itself.
- Keep untrusted data separate from instructions.
- Specify output schemas or formats when consistency matters.
- Define success criteria and evaluate against representative cases.
- Use the model's native tool and effort controls rather than compensating with ever-longer prose.
- Test prompt changes against the model and environment where they will actually run.

## What to revisit when switching models

| Area | What may change | What to do |
| --- | --- | --- |
| Verbosity | A new model may calibrate output length differently. | Set an explicit response length only when the default misses your product requirement. |
| Initiative and scope | Some models may do more autonomously; others follow the literal request narrowly. | State what is in scope and what is out of scope. Avoid generic "do everything" instructions. |
| Tool use | The model may prefer reasoning or tools differently. | Name the tool and explain why/when it is needed if tool use is essential; verify the tool is configured. |
| Long-running work | Progress reporting, completion behavior, and delegation can change. | Specify milestones and completion criteria; don't demand status messages after an arbitrary number of tool calls unless your product needs that behavior. |
| Thinking and effort | API controls and defaults can change between model versions. | Use the current model's supported API parameters. Do not copy deprecated thinking-token settings from old examples. |
| UI generation | Design defaults and frontend tendencies can shift. | Give context-specific design direction or a small reference, then inspect the rendered UI. |
| API output | Structured output, JSON behavior, and instruction adherence can change. | Validate against a schema and run regression evals on the target model. |

## Avoid obsolete scaffolding

Older prompt recipes sometimes add several layers of anti-laziness wording, forced chain-of-thought requests, repeated reminders to use tools, or progress updates after every few operations. Do not carry those instructions forward automatically.

For example, Anthropic's current guidance includes model-specific migration advice and, for some newer models, recommends reducing legacy prompting that over-forces tool usage or interim messages. The correct change depends on the exact model and observed behavior, not a blanket rule that every newer model needs a shorter prompt.

Ask for concise findings, decisions, assumptions, and verification evidence. Do not ask a model to reveal private chain-of-thought.

## Model, effort, and prompt are separate controls

A prompt should not try to compensate for every performance problem. When using the API or Claude Code:

1. Confirm the selected model identifier.
2. Check the current model-specific prompting page.
3. Use the model's supported effort/thinking settings where available.
4. Keep the prompt focused on the intended task and observable result.
5. Run the eval suite on the exact model, tool configuration, and settings you intend to ship.

A change that helps one model may hurt another. Record the model and relevant settings with evaluation results.

## Record the environment

Run these commands in the environment where Claude Code is installed:

```bash
claude --version
claude --help
```

Use the exact version string in bug reports and evaluation notes. Do not write "tested against latest Claude Code" unless that version was actually installed and tested.

For API prompt testing, record the exact model ID returned by the API configuration, not just a UI label such as "Sonnet" or "Opus".

## Evaluation rule

When changing models, run:

```bash
python scripts/run_prompt_evals.py --live --model <model-alias-or-id>
```

Compare failures as well as pass rates. If a model produces a different but valid prompt format, improve the evaluator rather than forcing every model to emit identical wording. The tests should measure user intent, proportionality, grounding, and safety—not superficial phrasing.

## References

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Anthropic: Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
- [Claude Code: CLI overview](https://code.claude.com/docs/en/overview)
- [Claude Code: Skills](https://code.claude.com/docs/en/skills)
