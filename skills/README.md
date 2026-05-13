# Skills Index

[中文 Skill 索引](README.zh-CN.md)

Each directly installable skill is kept in its own folder. Copy the folder that contains `SKILL.md` into your Codex skills directory.

## Directly Installable Top-Level Skills

| Folder | Main use |
| --- | --- |
| `academic-paper` | Academic paper planning, drafting, revision, citation, and formatting workflow. |
| `academic-paper-reviewer` | Multi-perspective academic manuscript review and editorial feedback. |
| `academic-pipeline` | End-to-end research pipeline orchestration from investigation to writing and review. |
| `agent-browser` | Browser automation workflows for Codex through the agent-browser CLI. |
| `awesome-ai-research-writing` | Wrapper around research-writing resources and models for academic writing assistance. |
| `deep-research` | Rigorous deep research, source verification, synthesis, and systematic-review style work. |
| `find-skills` | Search for useful skills and decide which ones are worth installing. |
| `gpt-image` | Generate image assets through GPT Image/OpenAI image models. |
| `gpt-image-2-style-library` | Select visual styles and prompts for GPT Image 2 style image generation. |
| `html-ppt-skill` | Create browser-based HTML presentations with reusable templates and themes. |
| `karpathy-guidelines` | Apply disciplined Andrej Karpathy-style coding and debugging habits. |
| `pandoc` | Convert Markdown and other document formats through Pandoc. |
| `paper-source-finder` | Find papers, classify publication type, check venue level, export tables, and download PDFs when appropriate. |
| `research-algorithm-checker` | Check research algorithm design and experiment logic. |
| `research-progress-tracker` | Track research progress, bottlenecks, next actions, and reporting structure. |
| `research-task-executor` | Execute research tasks according to a structured plan. |
| `research-writing-skill` | Academic research writing assistance. |
| `web-access` | Web search and browser-like access workflows. |

## Collection Or Support Folders

| Folder | What it contains |
| --- | --- |
| `academic-research-common` | Shared references and common protocols used by the academic research skills. It is not a standalone skill because it has no top-level `SKILL.md`. |
| `nature-skills` | A collection of nested Nature-related skills. Install the nested folders that contain `SKILL.md`, such as `nature-reader`, `nature-polishing`, `nature-citation`, `nature-data`, `nature-figure`, `nature-response`, and `nature-paper2ppt`. |
| `research-start-codex-guide` | Local guide material for using the research-start workflow. It is support documentation rather than a direct skill. |

## Recommended Installation Pattern

Install only the skills you need. For example:

```bash
mkdir -p ~/.codex/skills
cp -r skills/paper-source-finder ~/.codex/skills/
cp -r skills/deep-research ~/.codex/skills/
cp -r skills/pandoc ~/.codex/skills/
```

For nested Nature skills:

```bash
cp -r skills/nature-skills/nature-reader ~/.codex/skills/
cp -r skills/nature-skills/nature-polishing ~/.codex/skills/
```

After copying skills, restart or reload Codex so it can discover the new `SKILL.md` files.
