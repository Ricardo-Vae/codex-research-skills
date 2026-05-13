Academic Research Skills for Codex
=================================

This folder provides the shared support files required by these four Codex-installed skills:

- `deep-research`
- `academic-paper`
- `academic-paper-reviewer`
- `academic-pipeline`

Codex adaptation notes
----------------------

- The original repository targets Claude Code.
- For Codex CLI in VS Code / WSL, use explicit invocation by skill name.
- Each of the four main skill folders is wired to the local `shared/` support files from this folder.

Recommended explicit invocations
--------------------------------

- `Use deep-research to investigate <topic>.`
- `Use academic-paper to draft a paper on <topic>.`
- `Use academic-paper-reviewer to review this manuscript.`
- `Use academic-pipeline to manage the full research-to-paper workflow.`

Tip
---

These skills are large and process-heavy. In Codex, explicit invocation is more reliable than hoping for automatic routing from a vague prompt.
