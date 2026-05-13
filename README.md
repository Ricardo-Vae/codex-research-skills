# Codex Research Skills

[中文使用说明](README.zh-CN.md) | [Skills 中文索引](skills/README.zh-CN.md)

A curated collection of Codex skills and Chinese research prompt templates for academic reading, literature search, paper writing, presentation generation, figure preparation, and research workflow management.

The repository is organized so that each skill lives in its own folder under `skills/`. A directly installable skill folder contains a `SKILL.md` file.

## Repository Layout

- `skills/`: skill folders and supporting shared folders. See [`skills/README.md`](skills/README.md) for the full index.
- `research-templates.md`: Chinese prompt templates for using the skills consistently.
- `THIRD_PARTY_NOTICES.md`: attribution and redistribution notes for bundled third-party skills.

## Install

Clone or download this repository, then copy the skill folders you need into your Codex skills directory.

```bash
git clone https://github.com/Ricardo-Vae/codex-research-skills.git
cd codex-research-skills
mkdir -p ~/.codex/skills
cp -r skills/<skill-name> ~/.codex/skills/
```

To install every directly installable top-level skill:

```bash
find skills -maxdepth 2 -name SKILL.md -printf '%h\n' \
  | while read -r dir; do cp -r "$dir" ~/.codex/skills/; done
```

Some folders are collections or shared support folders rather than direct skills. For example, `nature-skills` contains multiple nested Nature-related skills, and `academic-research-common` contains shared references used by the academic research skills.

## Use

Invoke a skill in Codex with:

```text
Use <skill-name> for this task.
Please follow the original SKILL.md workflow completely.
```

The template file is only a convenience layer for writing good task prompts. The authoritative workflow is always the corresponding `SKILL.md`.

## Privacy

This repository is intended to contain only reusable skill instructions, scripts, references, and templates. It should not include local machine paths, API keys, environment files, private project data, or personal configuration.

Before publishing or updating the repository, scan for secrets and local paths.

## License And Attribution

Different included skills may come from different upstream sources and may carry their own licenses. Check each skill folder and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) before redistribution or modification.
