# Prompt Refiner invocation settings

**The default is opt-in on both surfaces.** The same skill instructions are distributed differently because Claude chat and Claude Code accept different frontmatter fields.

## What happens once the skill is invoked

Invocation is still opt-in. After you invoke it, the skill refines your request and then does the task in the same reply (**refine and run**). To receive only a prompt and have nothing executed, say "give me the prompt" or "prompt only". Refinement never grants extra permission: destructive or externally consequential actions still need your explicit approval.

## Claude Code

The repository's Claude Code skill includes:

```yaml
user-invocable: true
disable-model-invocation: true
```

This means it appears as a user-invocable `/prompt-refiner` skill but is not selected automatically by Claude. Use:

```text
/prompt-refiner [your rough request]
```

Do not remove `disable-model-invocation: true` unless you deliberately want Claude Code to be able to select the skill automatically. If you change it locally, keep the description narrow so ordinary coding, writing, and research requests are not intercepted.

## Claude chat

Claude chat uploads accept the standard Agent Skills frontmatter, not Claude Code-only invocation controls. The packaging script removes the two Claude Code-only fields when building the ZIP:

```bash
python scripts/package_skill.py
```

Upload `dist/prompt-refiner.zip` through **Customize → Skills** or the current **Plugins → Add → Upload plugin** flow. Claude chat selects enabled skills based on their descriptions and the current request. This skill's description says to use it only when the user explicitly asks for prompt writing or improvement. To invoke it clearly, say:

```text
Use the Prompt Refiner skill to improve this prompt: [your draft]
```

Turn the skill off in Claude settings when you do not want Claude chat to consider it.

## Optional automatic use for prompt-writing requests

The default remains explicit invocation. If you deliberately want Claude Code to auto-select the skill for prompt-writing requests, set `disable-model-invocation: false` in your personal installed copy and retain the narrow description. This is different from automatically refining every task. Do not commit a personal preference to a shared project unless the whole team agrees.

Always-on refinement for every substantive task is not recommended: it can slow ordinary conversations and make already-clear requests worse. For predictable behavior, keep Claude Code manual-only and ask Claude chat to use the skill by name when required.

## Claude account skill sync

Skills enabled in your Claude account can sync into Claude Code v2.1.273 or later when you sign in with the same Claude account. Skills do not sync into Claude Code sessions authenticated with an API key. A local installation remains available for that setup.

Official references: [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [Claude Code skills](https://code.claude.com/docs/en/skills).
