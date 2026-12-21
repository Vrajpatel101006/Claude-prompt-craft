# Optional token-saving tools

**Retrieval date: 2026-12-17.** These figures were checked against the cited sources on that date. Project-reported output compression is not the same as independently measured total-session cost or bill reduction.

## Caveman

Official project: https://github.com/JuliusBrussee/caveman

- Project README reports an average 65% output-token reduction across 10 chat-style prompts (range 22%–87%); project-reported, not a full agent-session result.
- JetBrains independently measured 8.5% fewer output tokens across 82 paired tasks (86 of 87 SkillsBench tasks). Caveman was forced on every reply; this is not a guarantee for normal automatic use. No detectable quality degradation appeared in that tested workload.
- The README estimates 1,000–1,500 extra input tokens per turn. That overhead can offset shorter outputs in brief sessions.

Caveman changes explanatory prose style; it does not compress shell output. Preserve clarity and exact code, commands, paths, and safety wording.

## RTK

Official project: https://github.com/rtk-ai/rtk

- RTK README reports up to 90% less Bash output presented to the agent; project-reported. Token counts are byte-based estimates, and this is not a 90% total-token or bill reduction.
- JetBrains independently tested RTK v0.43.0 with Claude Code 2.1.201 and claude-sonnet-5 on 86 of 87 SkillsBench tasks. Median paired task cost was +7.6% in the low-effort run and +0.1% in the high-effort run; scores were statistically indistinguishable. Results apply only to that test setup.
- RTK rewrites eligible Bash commands. Built-in Read, Grep, and Glob calls do not pass through its Bash hook.

RTK may help when terminal output dominates context; it does not compress every read/search call. Large shell-output reductions do not guarantee lower total cost.

## Safe selection and installation

Options: 1) None 2) Caveman 3) RTK 4) Both. Do not install or enable anything automatically. A choice of 2, 3, or 4 permits only manual, user-executed instructions.

After selection, re-check current official documentation and installation details for each chosen tool. State confirmed files/settings that will change; do not infer paths or configuration. If the official docs cannot be re-checked, say so, provide the official repository URL above, and give no commands, setup steps, paths, or file-change claims from memory. For Both, verify each separately; do not imply they are guaranteed to work better together.

Sources:
- Caveman README: https://github.com/JuliusBrussee/caveman
- JetBrains Caveman benchmark: https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/
- RTK README: https://github.com/rtk-ai/rtk
- RTK installation: https://github.com/rtk-ai/rtk/blob/develop/INSTALL.md
- RTK quick start: https://github.com/rtk-ai/rtk/blob/develop/docs/guide/getting-started/quick-start.md
- JetBrains RTK benchmark: https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/
