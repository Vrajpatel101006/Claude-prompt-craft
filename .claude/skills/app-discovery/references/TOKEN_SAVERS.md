# Optional token-saving tools: Caveman and RTK

**Retrieval date: 2026-12-17.** The figures below were checked against their cited source URLs on this date. Project-reported output compression is not the same as independently measured total-session cost or total bill reduction.

## Caveman

**Official project:** https://github.com/JuliusBrussee/caveman

- The current project README reports an average **65% output-token reduction** across **10 chat-style prompts**, with results ranging from **22% to 87%** (project-reported). This measures output tokens for one-question/one-answer prose prompts, not full agentic coding sessions or total session cost. **Source:** [Caveman README](https://github.com/JuliusBrussee/caveman), retrieved 2026-12-17.
- JetBrains independently measured **8.5% fewer output tokens** across **82 paired tasks** in its full agentic run; the benchmark comprised **86 of 87 SkillsBench tasks**. Caveman was forcibly activated on every reply, so this is an upper-bound-style result rather than a promise about normal automatic use (independently measured). **Source:** [JetBrains Caveman benchmark](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/), retrieved 2026-12-17.
- JetBrains reported no detectable task-quality degradation in those paired tasks: the arms were statistically indistinguishable. This result is limited to the tested model, harness, and workload. **Source:** [JetBrains Caveman benchmark](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/), retrieved 2026-12-17.
- The project README estimates the skill adds approximately **1,000–1,500 input tokens per turn** (project-reported). That overhead can offset output savings in short or already-terse sessions. **Source:** [Caveman README](https://github.com/JuliusBrussee/caveman), retrieved 2026-12-17.

Sources:
- Caveman project README, metrics retrieved 2026-12-17: https://github.com/JuliusBrussee/caveman
- JetBrains, *Does Speaking to Agents Like Cavemen Really Save 65% of Tokens? We Test*, retrieved 2026-12-17: https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/

**What it does:** a style skill that asks the model to make explanatory prose shorter while preserving code, commands, paths, and other exact payloads. It changes response style; it is not a command-output compressor.

**Trade-offs:** it may make prose shorter, but the real agentic output reduction in the cited independent test was much smaller than the project's chat-style figure. The added instruction tokens can offset savings in short sessions. Preserve clarity, safety wording, and important explanations. Do not promise a total-cost reduction.

**Installation:** do not provide an install command or claim a current install route from this summary. If the user selects Caveman, re-check the official project documentation for the current agent-specific installation path and describe only the files/settings that the current documentation confirms.

## RTK

**Official project:** https://github.com/rtk-ai/rtk

- The current RTK README says it can reduce **up to 90% of Bash output** presented to the agent (project-reported). This is output compression, not a 90% reduction in total prompt tokens or the user's bill. RTK estimates token counts from bytes, so absolute token counts are approximate. **Source:** [RTK README](https://github.com/rtk-ai/rtk), retrieved 2026-12-17.
- JetBrains independently tested **RTK v0.43.0** with Claude Code **2.1.201** and `claude-sonnet-5` on **86 of 87 SkillsBench tasks**. In the low-effort run, **80 clean pairs** showed a **7.6% higher median cost per task** with RTK. In the high-effort run, the median paired cost delta was **+0.1%**. The measured task scores were statistically indistinguishable in both runs (independently measured). These findings apply to that tested version, model, harness, and workload—not every setup. **Source:** [JetBrains RTK benchmark](https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/), retrieved 2026-12-17.
- RTK rewrites eligible Bash tool calls. Claude Code's built-in `Read`, `Grep`, and `Glob` tools do not pass through the Bash hook, so those calls are not automatically compressed by that hook (project documentation). **Source:** [RTK README](https://github.com/rtk-ai/rtk), retrieved 2026-12-17.

Sources:
- RTK project README, metrics and hook scope retrieved 2026-12-17: https://github.com/rtk-ai/rtk
- RTK installation guide: https://github.com/rtk-ai/rtk/blob/develop/INSTALL.md
- RTK quick start: https://github.com/rtk-ai/rtk/blob/develop/docs/guide/getting-started/quick-start.md
- JetBrains, *Does “rtk” skill really cut agent tokens by 60–90%? We tested it*, retrieved 2026-12-17: https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/

**What it does:** intercepts supported shell commands and returns compact output. Its benefit depends on how much of the agent's work passes through supported Bash commands and whether compressed output avoids extra follow-up reads.

**Trade-offs:** useful to evaluate when terminal output is a major source of context; it does not automatically compress every built-in read/search tool. Independent results above show that large shell-output reductions do not guarantee a lower total bill. Treat it as an experiment and compare real task costs and outcomes before relying on it.

**Installation:** do not provide commands, settings paths, or expected file changes from this summary. If the user selects RTK, re-check the official README, installation guide, and quick-start documentation for the current platform/agent route before giving user-executed setup steps. State exactly which files/settings the current documentation says will change; do not infer any.

## Stage 8 user choice

Ask the user to choose exactly one:

1. Caveman
2. RTK
3. Both
4. Neither

Do not install or enable anything in response to a selection. A selection authorizes only the delivery of manual instructions; the user must execute them. Re-check current official documentation only after the user selects Caveman, RTK, or Both. If they choose Neither, no installation research is needed. If they choose Both, show the two verified install scopes separately and do not imply they share configuration or are guaranteed to work better together.
