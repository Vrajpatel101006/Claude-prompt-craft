# Optional token-saving tools: Caveman and RTK

**Retrieval date for the sources below: 2026-12-17.** Re-check official documentation before every Stage 8 recommendation. Figures are not interchangeable: some measure response tokens or shell output, while others measure total task/session cost.

## Caveman

**Official project:** https://github.com/JuliusBrussee/caveman

- The project README reports a controlled benchmark of **32 coding and operations tasks** (project-reported), with **32/32 tasks passed** (project-reported), a **42.9% session-cost reduction** (project-reported), and a **16.3% reduction in total session input tokens** (project-reported). **Source:** [Caveman README](https://github.com/JuliusBrussee/caveman), retrieved 2026-12-17. The project labels this a controlled benchmark and notes one task per item, so it is not a universal guarantee or an independent replication.
- JetBrains independently measured **8.5% fewer output tokens** on **82 paired coding tasks** when Caveman was forcibly activated in Claude Code (independently measured). JetBrains explicitly describes that as an upper-bound / forced-activation result; its result is much lower than the project's advertised chat-style saving, because agentic output contains code and tool calls that the skill preserves. **Source:** [JetBrains benchmark, published July 2026](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/), retrieved 2026-12-17.
- JetBrains found no detectable task-quality degradation in that benchmark, but this should not be generalized to every model, task, or version.
- The project README says its rules cost about **1,160 input tokens** (project-reported) in the example run; this is an overhead to include when considering short sessions. **Source:** [Caveman README](https://github.com/JuliusBrussee/caveman), retrieved 2026-12-17.

Sources:
- Caveman project README, metrics retrieved 2026-12-17: https://github.com/JuliusBrussee/caveman
- JetBrains, *Does Speaking to Agents Like Cavemen Really Save 65% of Tokens? We Test*, published July 2026, retrieved 2026-12-17: https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/

**What it does:** a style skill that asks the model to make explanatory prose shorter while preserving code, commands, paths, and other exact payloads. It changes response style; it is not a command-output compressor.

**Trade-offs:** easy to try as an opt-in skill; may reduce explanatory verbosity, but savings on real coding-agent sessions can be modest, and the extra instruction tokens can offset savings in short sessions. Keep clarity, safety wording, and important explanations intact.

**Manual skill-only setup:** the project's documented skill route is:

~~~bash
npx skills add JuliusBrussee/caveman -g
~~~

This adds the skill at user scope. The cited skill-only instructions do not specify a Claude Code settings.json change. The broader Caveman CLI installer is a different, wider setup and can configure multiple detected agents and hooks; do not substitute it for this skill-only route without explaining the expanded scope. Verify the destination and files shown by the installer before accepting.

## RTK

**Official project:** https://github.com/rtk-ai/rtk

- The RTK README says its shell-command compressor can reduce **command output by up to 90%** (project-reported). This refers to output bytes/text presented to the agent, not total prompt tokens or total bill. **Source:** [RTK README](https://github.com/rtk-ai/rtk), retrieved 2026-12-17.
- JetBrains independently tested RTK **v0.43.0** (independently measured) in Claude Code against **86 benchmark tasks** (independently measured; **80 clean pairs**, independently measured). Their paired analysis found **7.6% higher median cost per task at low reasoning effort** (independently measured) and **0.1% median cost increase at high effort** (independently measured), with task quality statistically indistinguishable in that benchmark. This is a specific version, model, harness, and workload—not a forecast for every environment. **Source:** [JetBrains RTK benchmark, published July 2026](https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/), retrieved 2026-12-17.
- RTK's hook rewrites eligible Bash commands. Built-in Claude Code Read, Grep, and Glob calls bypass the Bash hook unless a separate pipeline is configured (project documentation).

Sources:
- RTK README, metrics and hook scope retrieved 2026-12-17: https://github.com/rtk-ai/rtk
- RTK installation guide, retrieved 2026-12-17: https://github.com/rtk-ai/rtk/blob/develop/INSTALL.md
- RTK quick start, retrieved 2026-12-17: https://github.com/rtk-ai/rtk/blob/develop/docs/guide/getting-started/quick-start.md
- JetBrains, *Does “rtk” skill really cut agent tokens by 60–90%? We tested it*, published July 2026, retrieved 2026-12-17: https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/

**What it does:** intercepts eligible shell commands and returns compact output. Its benefit depends on how much of the agent's work passes through supported shell commands and on whether compressed output avoids extra follow-up reads.

**Trade-offs:** useful to evaluate when terminal output is a major source of context; it does not automatically compress every built-in read/search tool. Independent results above show that large shell-output reductions do not guarantee a lower total bill. Treat it as an experiment and compare real task costs and outcomes before relying on it.

**Manual setup and exact documented settings files (Claude Code):**

1. Read the official installation and quick-start pages first. Check whether RTK is already installed before proceeding.
2. For a global setup, the documented command is rtk init --global. The official guide says this registers the hook in ~/.claude/settings.json, writes ~/.claude/RTK.md, and creates a backup ~/.claude/settings.json.bak.
3. For project-only setup, run rtk init from that project. The official guide says it registers the hook in the project's .claude/settings.local.json, adds a RTK block to ./CLAUDE.md, creates .rtk/filters.toml, and may add **/.claude/settings.local.json to the user's global Git excludes file if the project is not already covered.
4. Review the proposed changes and backup before restarting Claude Code. Use the documented uninstall process to remove it.

These are user-executed instructions only. Never run the install, modify those settings, or bundle the executable as part of App Discovery. Re-check the current upstream documentation because filenames, install scopes, and hook behavior can change.

## Stage 8 user choice

Ask the user to choose exactly one:

1. Caveman
2. RTK
3. Both
4. Neither

Do not install or enable anything in response to a selection. A selection authorizes only the delivery of manual instructions; the user must execute them. If they choose Both, show two clearly separate install scopes and do not imply they share configuration or are guaranteed to work better together.
