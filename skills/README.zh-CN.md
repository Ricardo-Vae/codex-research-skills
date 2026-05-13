# Skills 中文索引

这个目录下面存放的是 Codex skills。一般来说，一个可以直接安装的 skill 文件夹里会有 `SKILL.md`。你可以把整个 skill 文件夹复制到自己的 Codex skills 目录中使用。

## 如何判断一个文件夹是不是 skill

如果文件夹中有：

```text
SKILL.md
```

它通常就是一个可以直接被 Codex 识别和调用的 skill。

如果文件夹没有顶层 `SKILL.md`，它可能是：

- 多个 skill 的集合目录。
- 给其他 skill 共用的支撑资料目录。
- 本地整理的说明文档目录。

## 可直接安装的顶层 skills

| 文件夹 | 中文说明 |
| --- | --- |
| `academic-paper` | 用于论文构思、结构设计、初稿写作、修改、引用和格式检查，适合写论文和改论文。 |
| `academic-paper-reviewer` | 用于多角度审稿，模拟审稿人、领域专家、方法学审查等视角检查论文问题。 |
| `academic-pipeline` | 用于组织完整科研流程，从调研、写作、实验记录到审查和交付。 |
| `agent-browser` | 用于浏览器自动化和网页操作，适合需要登录、抓取页面、执行网页流程的任务。 |
| `awesome-ai-research-writing` | 围绕 AI 辅助科研写作资源整理的 skill，适合论文写作和科研表达参考。 |
| `deep-research` | 用于深度调研、资料核查、证据综合、综述式研究和系统性检索。 |
| `find-skills` | 用于帮你寻找、比较和推荐其他 skill，适合不知道该装什么 skill 时使用。 |
| `gpt-image` | 用于调用图像生成模型生成科研插图、PPT 图、概念图等图片素材。 |
| `gpt-image-2-style-library` | 用于选择 GPT Image 2 风格和构图提示词，适合先确定图片视觉方向。 |
| `html-ppt-skill` | 用于制作浏览器可打开的 HTML PPT，适合网页演示、组会展示和轻量交互展示。 |
| `karpathy-guidelines` | 用于代码开发和调试时遵循更严格的工程习惯，减少乱改和盲目试错。 |
| `pandoc` | 用于 Markdown、docx、PDF、HTML 等文档格式转换。 |
| `paper-source-finder` | 用于搜索论文、判断期刊/会议/预印本、查询期刊或会议等级、导出表格、按需下载 PDF。 |
| `research-algorithm-checker` | 用于检查科研算法设计、实验逻辑、对比方案和方法合理性。 |
| `research-progress-tracker` | 用于整理当前科研进展、瓶颈、下一步计划和组会汇报思路。 |
| `research-task-executor` | 用于按科研任务计划执行具体步骤，适合把复杂任务拆解后推进。 |
| `research-writing-skill` | 用于科研写作辅助，包括表达、结构、逻辑和学术语气优化。 |
| `web-access` | 用于联网搜索、网页访问和网页内容处理。 |

## 集合目录或支撑目录

| 文件夹 | 中文说明 |
| --- | --- |
| `academic-research-common` | 学术研究相关 skill 共用的协议、模板和参考资料，不是单独 skill。 |
| `nature-skills` | Nature 风格相关 skill 集合，里面有多个子 skill，需要安装子文件夹。 |
| `research-start-codex-guide` | 科研启动工作流的说明材料，主要是使用指南，不是单独 skill。 |

## `nature-skills` 里面的子 skills

`nature-skills` 是一个集合目录，它下面这些子文件夹才是具体 skill：

| 子文件夹 | 中文说明 |
| --- | --- |
| `nature-citation` | 用于 Nature 风格引用、参考文献和来源处理。 |
| `nature-data` | 用于数据可用性、数据声明、数据仓库和 FAIR 原则相关检查。 |
| `nature-figure` | 用于 Nature 风格科研图表设计、图注、版式和质量检查。 |
| `nature-paper2ppt` | 用于把论文内容转换成适合展示的 PPT 结构。 |
| `nature-polishing` | 用于 Nature 风格学术表达润色和段落改写。 |
| `nature-reader` | 用于阅读和理解 Nature 风格论文。 |
| `nature-response` | 用于审稿意见回复、逐条 response 和修改说明。 |

安装示例：

```bash
cp -r skills/nature-skills/nature-reader ~/.codex/skills/
cp -r skills/nature-skills/nature-polishing ~/.codex/skills/
cp -r skills/nature-skills/nature-response ~/.codex/skills/
```

## 推荐安装方式

只安装你当前需要的 skill，仓库不要求一次性全部安装。例如做论文检索和写作，可以先装：

```bash
mkdir -p ~/.codex/skills
cp -r skills/paper-source-finder ~/.codex/skills/
cp -r skills/deep-research ~/.codex/skills/
cp -r skills/academic-paper ~/.codex/skills/
cp -r skills/pandoc ~/.codex/skills/
```

如果你想全局使用，可以把需要的 skill 都复制到：

```bash
~/.codex/skills
```

复制完成后，重启 Codex 或刷新 VS Code/Codex 环境。

## 调用示例

寻找论文并判断来源等级：

```text
Use paper-source-finder for this task.
请严格按照该 skill 的原始 SKILL.md 完整流程执行，不要简化方法。

请围绕【你的主题】寻找论文，判断每篇论文是期刊、会议还是预印本，
并给出来源、等级、链接、PDF 下载情况和推荐理由。
```

做深度调研：

```text
Use deep-research for this task.
请严格按照该 skill 的原始 SKILL.md 完整流程执行，不要简化方法。

请围绕【你的研究问题】做系统调研，给出关键论文、争议点、证据强弱和未来方向。
```

写论文或改论文：

```text
Use academic-paper for this task.
请严格按照该 skill 的原始 SKILL.md 完整流程执行，不要简化方法。

请根据【我的材料/实验结果/论文草稿】帮我改进论文结构、逻辑和学术表达。
```

制作 HTML PPT：

```text
Use html-ppt-skill for this task.
请严格按照该 skill 的原始 SKILL.md 完整流程执行，不要简化方法。

请根据【项目/论文/实验结果】制作一份中文科研汇报 HTML PPT。
```

转换文档格式：

```text
Use pandoc for this task.
请严格按照该 skill 的原始 SKILL.md 完整流程执行，不要简化方法。

请把【Markdown 文件路径】转换成 docx，并说明输出文件位置。
```

## 使用原则

- `SKILL.md` 是每个 skill 的权威说明。
- `research-templates.md` 是提示词模板，不替代 `SKILL.md`。
- 如果你希望 Codex 完整使用某个 skill，请在提示词里明确写“严格按照原始 SKILL.md 完整流程执行，不要简化方法”。
- 第三方 skill 的授权和限制请查看对应文件夹里的 `README`、`LICENSE` 和仓库根目录的 `THIRD_PARTY_NOTICES.md`。
