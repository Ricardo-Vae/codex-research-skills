# Codex Research Skills 中文使用说明

这是一个面向 Codex / VS Code Codex 插件使用场景整理的科研技能库，主要用于论文阅读、文献检索、论文写作、科研汇报、PPT 制作、图片生成、格式转换和研究流程管理。

仓库已经按“一个 skill 一个文件夹”的方式整理。可直接安装的 skill 文件夹里都会有 `SKILL.md`，Codex 读取的核心指令也在这个文件里。

## 仓库结构

| 路径 | 作用 |
| --- | --- |
| `skills/` | 所有 skill 文件夹和少量支撑文件夹。 |
| `skills/README.md` | 英文 skill 索引。 |
| `skills/README.zh-CN.md` | 中文 skill 索引和安装说明。 |
| `research-templates.md` | 中文提示词模板合集，方便在 Codex 里复制使用。 |
| `THIRD_PARTY_NOTICES.md` | 第三方 skill 的来源、许可和再分发提醒。 |

## 快速安装

先克隆仓库：

```bash
git clone https://github.com/Ricardo-Vae/codex-research-skills.git
cd codex-research-skills
```

创建 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
```

安装某一个 skill，例如 `paper-source-finder`：

```bash
cp -r skills/paper-source-finder ~/.codex/skills/
```

安装多个常用科研 skill：

```bash
cp -r skills/paper-source-finder ~/.codex/skills/
cp -r skills/deep-research ~/.codex/skills/
cp -r skills/academic-paper ~/.codex/skills/
cp -r skills/pandoc ~/.codex/skills/
```

复制完成后，重启 Codex 或刷新 VS Code/Codex 环境，让 Codex 重新发现新的 `SKILL.md`。

## 在 Codex 里怎么用

最推荐的方式是在提示词开头明确写：

```text
Use paper-source-finder for this task.
请严格按照该 skill 的原始 SKILL.md 完整流程执行，不要简化方法。

我的需求是：
请围绕“视觉语言导航中的推理时间和导航时间比较”寻找论文，
判断每篇论文是期刊、会议还是预印本，
并给出发表来源、等级信息、链接和可下载 PDF 情况。
```

如果你不知道该用哪个 skill，可以先用：

```text
Use find-skills for this task.

我想完成的任务是：
【写清楚你的任务】

请帮我判断最适合使用哪些 skill，并说明原因。
```

## `research-templates.md` 怎么用

`research-templates.md` 是一份中文提示词模板合集。你可以打开后按目录选择需要的模板，然后复制到 Codex 对话框里，再把其中的占位内容替换成自己的项目路径、论文主题、输出格式等。

需要注意：

- `research-templates.md` 只是提示词模板，方便你更稳定地调用 skill。
- 真正权威的执行方法仍然是每个 skill 文件夹里的 `SKILL.md`。
- 如果模板里写了“严格按照原始 SKILL.md 完整流程执行”，意思是让 Codex 不要只按模板做一个简化版，而是要读取并遵循对应 skill 的完整方法。

## 常用组合

文献检索和论文来源判断：

```text
Use paper-source-finder for this task.
```

深度调研和综述整理：

```text
Use deep-research for this task.
```

论文写作、润色和结构修改：

```text
Use academic-paper for this task.
```

Markdown 转 Word / PDF：

```text
Use pandoc for this task.
```

HTML 网页版 PPT：

```text
Use html-ppt-skill for this task.
```

图片生成和科研图示风格设计：

```text
Use gpt-image-2-style-library and gpt-image for this task.
```

## 关于中文用户的路径说明

如果你在 Windows 的 VS Code 里使用 WSL，建议在 WSL 终端里执行安装命令。通常 Codex 会读取 Linux 用户目录下的：

```bash
~/.codex/skills
```

如果你的 Codex 环境使用的是 Windows 用户目录，则需要把 skill 复制到 Windows 对应的 `.codex/skills` 目录。具体以你的 Codex 插件实际读取位置为准。

## 许可和隐私提醒

这个仓库包含一些第三方 skill 或基于第三方项目整理的 skill。使用、修改、转发前请查看：

- 每个 skill 文件夹里的 `README` / `LICENSE`
- `THIRD_PARTY_NOTICES.md`

请不要把自己的 API key、本地路径、私人项目数据、中转站地址或个人配置文件提交到公开仓库。
