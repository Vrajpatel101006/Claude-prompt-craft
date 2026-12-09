# Video Inspirations

**Source:** [The Claude Code prompting talk](https://www.youtube.com/watch?v=XFYUKBPfUMw)

The talk influenced three design choices in this repository:

1. **Explore before editing.** Start unfamiliar codebase work by asking Claude Code to explain the architecture, trace actual behavior, and inspect repository evidence. This helps reveal what the agent can discover without guessing.
2. **Scale planning to the task.** For broad or uncertain work, ask for an investigation and plan before implementation. Do not force the same ceremony onto a small, clearly scoped change.
3. **Close the loop.** Give Claude a way to inspect or test the result, then iterate. A prompt should make the expected outcome and meaningful verification clear.

A further inspiration was the use of a prompt improver: an ordinary request can be reviewed and clarified before it is handed to a coding agent. This repository implements that idea as the opt-in `/prompt-refiner` skill.

These are high-level takeaways written independently. They are not a transcript or a timestamp-by-timestamp retelling. For current product behavior, use Anthropic's [Claude Code documentation](https://code.claude.com/docs/en/overview) and [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).
