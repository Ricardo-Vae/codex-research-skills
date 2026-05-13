# Codex Skills 中文模板总表

> 最后更新：2026-05-12（Asia/Shanghai）

这份文件是给你在 `VS Code + WSL + codex` 里长期复用的技能模板总表。

使用原则：

1. 在 `codex` 里尽量显式点名 skill 名称。
2. 先说清楚目标，再让 skill 工作。
3. 对大型流程型 skill，不要一句话让它“全自动跑完”，而是先让它告诉你当前阶段和下一步建议。
4. 模板只用于帮你快速说明任务输入，不替代原 skill 的完整方法；真正执行时必须以对应 `SKILL.md` 的完整 workflow、规则、输出格式和 QA 要求为准。
5. 对科研代码仓库，优先顺序通常是：
   `research-progress-tracker -> research-algorithm-checker -> research-task-executor`

说明：

- 这里收录的是你当前 `~/.codex/skills/` 下**可直接使用**或**可直接参考调用**的 skills。
- 如果你复制下面任意模板使用，默认都包含这条约束：**请严格按照该 skill 的 `SKILL.md` 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。**
- 一些目录只是依赖或说明文件，不是独立 skill，放在文末“非直接调用目录”。
- 后续你新增 skill，我可以继续增量更新这份文件。

---

## 目录

- [如何使用这份文件](#how-to-use)
- [当前项目最推荐的起手顺序](#recommended-order)
- [常用组合模板](#common-combos)
- [research-progress-tracker：科研项目状态盘点](#research-progress-tracker)
- [research-algorithm-checker：算法与实现审查](#research-algorithm-checker)
- [research-task-executor：科研编码任务执行](#research-task-executor)
- [karpathy-guidelines：小改动、少过度设计的约束层](#karpathy-guidelines)
- [deep-research：深度文献调研与研究问题澄清](#deep-research)
- [paper-source-finder：论文检索、来源判定、等级筛选与 PDF 下载](#paper-source-finder)
- [pandoc：Markdown / DOCX / PDF / HTML 格式转换](#pandoc)
- [html-ppt：制作可演示的 HTML PPT / Slides](#html-ppt)
- [pptx：制作和编辑可在 PowerPoint 里继续修改的 .pptx](#pptx)
- [pptx 常用模板合集：生成、改稿、项目理解、两阶段确认](#pptx-templates)
- [academic-paper：论文写作与修稿](#academic-paper)
- [academic-paper-reviewer：模拟同行评审](#academic-paper-reviewer)
- [academic-pipeline：研究到论文的全流程编排](#academic-pipeline)
- [nature-skills：Nature / CNS 风格科研写作与发表工具包](#nature-skills)
- [research-writing：科研写作 Prompt 库](#research-writing)
- [awesome-ai-research-writing：写作工具索引与路线参考](#awesome-ai-research-writing)
- [openai-docs：查 OpenAI 官方文档](#openai-docs)
- [imagegen：生成或编辑图片](#imagegen)
- [gpt-image：GPT Image 2 科研 PPT 视觉素材生成](#gpt-image)
- [gpt-image-2-style-library：GPT Image 2 风格库与提示词方案](#gpt-image-2-style-library)
- [find-skills：查找更多可安装 skills](#find-skills)
- [agent-browser：真实浏览器自动化](#agent-browser)
- [web-access：更强的网页搜索与登录态访问](#web-access)
- [skill-installer：安装新的 Codex skills](#skill-installer)
- [skill-creator：创建或改造 skill](#skill-creator)
- [plugin-creator：创建 Codex 插件骨架](#plugin-creator)
- [非直接调用目录说明](#non-callable-dirs)

---

<a id="how-to-use"></a>
## 如何使用这份文件

最稳的调用方式：

```text
Use <skill-name> for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。
请全程使用中文。
请严格按照该 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。
先解释你的理解，再开始执行。
如果需要修改文件，请优先采用最小可行改动。
```

重要约束：

- 本文件里的每个模板都是“调用入口”和“任务输入格式”，不是对原 skill 的简化替代。
- 执行任何模板时，都应先读取对应 skill 的 `SKILL.md`，并遵循其中的 workflow、工具策略、边界条件、输出格式和检查要求。
- 如果模板摘要和 `SKILL.md` 细节不一致，以 `SKILL.md` 为准。

如果你要指定文件、论文、函数或目标，建议加上：

```text
我要处理的对象是：
- 文件/模块：……
- 目标：……
- 重点关注：……
```

---

<a id="recommended-order"></a>
## 当前项目最推荐的起手顺序

按你现在的目录看，你手头更像是科研代码仓库，例如：

- `DV-VLN`
- `HGPG`
- `NavComposer`
- `AstraNav-Memory`
- `NavCoT`
- `Matterport3DSimulator`

所以最推荐的起手顺序是：

1. `research-progress-tracker`
2. `research-algorithm-checker`
3. `research-task-executor`
4. `deep-research`
5. `academic-paper`
6. `academic-paper-reviewer`
7. `academic-pipeline`

简单理解：

- 先盘点项目状态
- 再审查算法和实现
- 再落具体代码任务
- 真要补文献或写论文时，再切换学术类 skill

---

<a id="common-combos"></a>
## 常用组合模板

说明：

- 组合模板只是把多个 skill 串成一个任务入口，不会简化任何 skill 的原始方法。
- 组合里点名的每个 skill 都应分别读取并遵循自己的 `SKILL.md` 完整工作流。
- 如果组合模板和某个 skill 的 `SKILL.md` 存在冲突，以该 skill 的 `SKILL.md` 为准。

### 组合 1：先盘点项目，再决定下一步

```text
Use research-progress-tracker for this repo.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。
同时遵循 karpathy-guidelines。

请先读取当前项目状态，并告诉我：
1. 这个项目现在做到哪一步
2. 最近关键改动是什么
3. 还缺哪些进度/实验记录文件
4. 下一步最值得优先推进的任务是什么

然后如果我确认某个任务，再切换到 research-task-executor。
```

### 组合 2：先查算法问题，再修代码

```text
Use research-algorithm-checker on this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。
同时遵循 karpathy-guidelines。

请先检查这个实现和论文是否一致，重点看：
1. 算法逻辑
2. 边界条件
3. 数值正确性
4. 性能隐患

最后告诉我最该先修哪一个问题。
如果我确认，再切换到 research-task-executor 执行修改。
```

### 组合 3：先做文献调研，再搭论文提纲

```text
Use deep-research to investigate this topic.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。
等研究问题和文献脉络明确后，再切换到 academic-paper。

研究主题：
【在这里写主题】

请先帮我：
1. 澄清研究问题
2. 梳理关键文献
3. 找出争议点和研究空白
4. 告诉我最值得写成论文的切入口
```

### 组合 4：写完后模拟审稿

```text
Use academic-paper-reviewer to review this manuscript.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请把这篇稿子当作准备投稿的论文来审，
并告诉我最应该优先修的三件事。

等我确认后，再切换到 academic-paper 帮我修稿。
```

### 组合 5：先找高质量论文，再进入文献分析

```text
Use paper-source-finder for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请先按下面要求帮我找论文：
1. 主题：【主题】
2. 只要【期刊 / 会议 / 两者都可以】
3. 等级要求：【例如 CCF A、CORE A、JCR Q1、ABS 3+】
4. 返回结构化表格

等候选论文筛出来后，
再切换到 deep-research 帮我做文献脉络分析。
```

---

<a id="research-progress-tracker"></a>
## research-progress-tracker：科研项目状态盘点

作用：

- 读取科研代码仓库当前状态
- 汇总 `PROGRESS.md / PIPELINE.md / EXPERIMENTS.csv / ISSUES.md`
- 帮你判断项目推进到哪一步
- 更适合“先看现状”，不是一上来改代码

你的环境注意点：

- 这个 skill 上游带有 git/commit/push 的自动化设定
- 你当前 WSL 里还没有配置全局 git 用户名/邮箱和 SSH key
- 所以先把它当成“项目状态盘点工具”，不要依赖它自动 push

模板 1：项目总盘点

```text
Use research-progress-tracker for this repo.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请先帮我做一次科研项目状态盘点：
1. 读取当前仓库结构
2. 如果存在 PROGRESS.md / PIPELINE.md / EXPERIMENTS.csv / ISSUES.md，就总结它们
3. 如果这些文件不存在，请告诉我缺哪些项目管理文件
4. 结合代码结构，判断这个项目目前所处阶段
5. 给我一个“现在最应该推进的下一步”

请全程使用中文，并尽量具体到文件和任务层面。
```

模板 2：补项目管理文件

```text
Use research-progress-tracker for this repo.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

如果当前项目缺少 PROGRESS.md / PIPELINE.md / EXPERIMENTS.csv / ISSUES.md，
请按最小可用原则帮我建立它们，
并告诉我每个文件后续应该怎么维护。
```

---

<a id="research-algorithm-checker"></a>
## research-algorithm-checker：算法与实现审查

作用：

- 检查代码实现是否和论文/伪代码/设计说明一致
- 查边界条件、shape/dtype、数值正确性、性能问题
- 特别适合算法复现、实验代码、模型推理逻辑检查

模板 1：论文对照检查

```text
Use research-algorithm-checker on this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要检查的对象是：
- 文件/模块：【文件路径或函数名】
- 对照依据：【论文名 / 方法名 / 伪代码 / 设计说明】
- 重点关注：算法逻辑 / 边界条件 / 数值正确性 / 性能问题

请按下面顺序执行：
1. 先解释这段实现当前在做什么
2. 再对照论文/设计说明检查是否一致
3. 明确指出 bug、逻辑偏差、潜在风险
4. 如果有问题，按“必须修 / 建议修 / 可选优化”分类
5. 最后告诉我最值得先修哪一个
```

模板 2：只查 bug 和风险

```text
Use research-algorithm-checker on this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请不要先改代码。
先从算法和实现角度审查这段逻辑，
重点查：
1. bug
2. 边界条件
3. 数值稳定性
4. 可能导致实验结果失真的实现问题
```

---

<a id="research-task-executor"></a>
## research-task-executor：科研编码任务执行

作用：

- 执行一个明确的科研编码任务
- 先调研再改，不盲写
- 适合“我已经知道我要改什么了”

模板 1：执行具体任务

```text
Use research-task-executor for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要你完成一个具体的科研编码任务：
【把任务写在这里】

要求：
1. 先理解需求，不要直接开写
2. 先调研相关代码路径
3. 给出最小可行实现方案
4. 再进行代码修改
5. 修改后告诉我影响了哪些文件、可能影响哪些实验
6. 如果需要补实验记录或进度记录，也请一起处理
```

模板 2：只先出实施方案

```text
Use research-task-executor for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要做的任务是：
【任务描述】

请先不要修改文件。
先告诉我：
1. 你准备改哪些文件
2. 你打算怎么改
3. 可能影响哪些下游实验或脚本
4. 你认为最小可行的实现是什么
```

---

<a id="karpathy-guidelines"></a>
## karpathy-guidelines：小改动、少过度设计的约束层

作用：

- 不是执行型主 skill，而是一个“做事风格约束层”
- 适合叠加到代码相关任务上
- 强调：
  - 先想清楚再改
  - 优先简单方案
  - 尽量小改动
  - 不过度设计

模板 1：搭配科研代码任务

```text
Use research-task-executor for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。
同时遵循 karpathy-guidelines。

要求：
1. 先理解问题
2. 优先最小可行改动
3. 不要过度设计
4. 不要做与当前任务无关的重构
5. 最后告诉我改动是否足以解决问题
```

模板 2：单独作为约束层

```text
Use karpathy-guidelines for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请按下面原则工作：
1. 先说明真实目标
2. 选择最简单且足够的方案
3. 保持改动尽量小
4. 不增加不必要抽象
5. 最后明确说明是否真的解决了问题
```

---

<a id="deep-research"></a>
## deep-research：深度文献调研与研究问题澄清

作用：

- 深度文献调研
- 系统综述
- 事实核查
- 研究问题澄清
- Socratic 式研究引导

模板 1：研究问题不清晰时

```text
Use deep-research to investigate this topic.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

研究主题：
【主题】

如果研究问题还不够清楚，请先帮我：
1. 澄清问题
2. 限定范围
3. 给出几个可行的研究问题版本
4. 告诉我哪个最值得做
```

模板 2：标准文献调研

```text
Use deep-research to investigate this topic.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请按下面方式工作：
1. 总结关键研究方向
2. 梳理代表性文献
3. 说明主要争议点
4. 找出研究空白
5. 用中文给出一个后续研究建议
```

模板 3：系统综述 / PRISMA 倾向

```text
Use deep-research for a systematic-review style investigation.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

主题：
【主题】

请尽量按系统综述思路工作：
1. 明确检索问题
2. 分类现有研究
3. 对证据强弱做区分
4. 指出方法偏差和研究不足
5. 给出综述结构建议
```

模板 4：事实核查

```text
Use deep-research to fact-check these claims.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请检查以下论断是否可靠：
【把论断写在这里】

要求：
1. 判断是否有足够文献支持
2. 标明证据强弱
3. 区分“明确支持 / 部分支持 / 不支持 / 证据不足”
4. 全程中文输出
```

---

<a id="paper-source-finder"></a>
## paper-source-finder：论文检索、来源判定、等级筛选与 PDF 下载

作用：

- 按主题、标题、DOI、作者或 venue 找论文
- 判断每篇是：
  - `journal`
  - `conference`
  - `preprint`
  - 或其他类型
- 判断 venue 等级
- 返回结构化论文信息和来源网页
- 可在 PDF 直接合法访问时下载 PDF
- 可导出 Markdown 表格 / CSV / JSON

适合场景：

- 想找某个主题下的高质量论文
- 想知道某篇论文到底是不是正式发表
- 想筛“只要顶会 / 只要 Q1 / 只要 ABS 3+”
- 想把检索结果导出成表格
- 想批量下载 open-access PDF

模板 1：按主题检索并返回表格

```text
Use paper-source-finder for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请按主题帮我搜索论文：
【主题】

要求：
1. 先找出相关论文
2. 判断每篇是期刊、会议还是预印本
3. 给出 venue 名称
4. 给出 venue 等级和所用 ranking framework
5. 返回字段：
   - 标题
   - 作者
   - 年份
   - 类型
   - venue
   - ranking
   - ranking framework
   - DOI
   - source URL
   - PDF URL
6. 最后导出成【Markdown 表格 / CSV / JSON】
7. 如果有可直接合法访问的 PDF，并且我说需要下载，也请下载到【目标目录】
```

模板 2：按等级筛选论文

```text
Use paper-source-finder for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请根据我的要求筛选论文：

- 主题： 【主题】
- 类型要求： 【期刊 / 会议 / 两者都可以 / 不要预印本】
- 等级要求： 【例如 CCF A 及以上 / CORE A* 或 A / JCR Q1 / ABS 3 以上】
- 年份范围： 【例如 2021-2026】
- 数量： 【例如 10 篇】
- 是否需要 DOI： 【是 / 否】
- 是否只要可直接下载 PDF： 【是 / 否】

请输出：
1. 最终筛选后的论文列表
2. 每篇论文的：
   - 标题
   - 作者
   - 年份
   - 类型
   - venue
   - ranking
   - ranking framework
   - DOI
   - source URL
   - PDF URL
   - 是否满足筛选条件
3. 如果某些论文被排除，请简要说明原因
```

模板 3：核实单篇论文

```text
Use paper-source-finder for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我核实这篇论文：
【论文标题 / DOI / URL】

告诉我：
1. 它是期刊、会议还是预印本
2. 正式发表 venue 是什么
3. venue 等级是什么
4. 原始来源网页地址是什么
5. 是否存在可直接合法下载的 PDF
```

模板 4：下载 open-access PDF

```text
Use paper-source-finder for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我找这个主题下的论文并下载所有可直接合法访问的 PDF：
【主题】

要求：
1. 先筛出相关论文
2. 标明每篇是期刊 / 会议 / 预印本
3. 给出 venue 和 ranking
4. 把可下载的 PDF 下载到：
   【目标目录】
5. 最后返回：
   - 论文信息表
   - 每个 PDF 的本地保存路径
```

你还可以直接参考这个 skill 自己附带的模板文件：

- [topic-search-export.md](~/.codex/skills/paper-source-finder/templates/topic-search-export.md)
- [ranking-filter-search.md](~/.codex/skills/paper-source-finder/templates/ranking-filter-search.md)

---

<a id="pandoc"></a>
## pandoc：Markdown / DOCX / PDF / HTML 格式转换

作用：

- 把 Markdown 转成 Word `docx`、PDF、HTML、LaTeX 等格式
- 把 `docx`、HTML、LaTeX 等文档转成 Markdown 或其他格式
- 适合论文草稿、项目文档、报告、课程作业、Google Docs 导入文件的格式转换
- 复杂排版可以搭配 `reference.docx`、LaTeX 模板或自定义 CSS

当前环境注意点：

- skill 已安装在 `~/.codex/skills/pandoc`
- 这个 skill 负责指导转换流程，真正执行转换还需要系统里安装 `pandoc`
- 如果要直接生成 PDF，通常还需要 LaTeX 引擎，例如 `xelatex`
- 中文 Markdown 转 PDF 时，优先要求使用 `xelatex`，避免中文和 Unicode 字符渲染失败

模板 1：Markdown 转 Word 和 PDF

```text
Use pandoc for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请把这个 Markdown 文件转换成 Word 和 PDF：
【填写 Markdown 文件路径】

要求：
1. 输出到原文件同一目录
2. Word 文件格式为 .docx
3. PDF 优先使用 xelatex，以便支持中文
4. 转换前先检查本机是否已安装 pandoc 和可用 PDF 引擎
5. 如果缺依赖，请告诉我需要安装什么，不要乱改原文件
```

模板 2：Markdown 转适合浏览器预览或打印的 HTML

```text
Use pandoc for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请把这个 Markdown 文件转换成 HTML：
【填写 Markdown 文件路径】

要求：
1. 使用 GitHub Flavored Markdown，也就是 `-f gfm`
2. 生成 standalone HTML
3. 保留表格、代码块、标题层级和列表结构
4. 如果适合，请加入简洁的 CSS，方便浏览器预览和打印成 PDF
```

模板 3：带目录和论文/报告元信息的转换

```text
Use pandoc for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请把这个 Markdown 报告转换成 docx 和 PDF：
【填写 Markdown 文件路径】

文档信息：
- 标题：【填写标题】
- 作者：【填写作者】
- 日期：【填写日期】

要求：
1. 添加目录，也就是 `--toc`
2. 目录深度设置为 2
3. PDF 页边距设置为 1 inch
4. 中文 PDF 使用 xelatex
5. 最后告诉我生成文件的完整路径
```

模板 4：使用 Word 样式模板转换

```text
Use pandoc for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请用指定的 Word 样式模板把 Markdown 转成 docx：
- Markdown 文件：【填写 Markdown 文件路径】
- Word 样式模板 reference.docx：【填写 reference.docx 路径】

要求：
1. 使用 `--reference-doc`
2. 保持正文结构不变
3. 输出到 Markdown 同目录
4. 转换后告诉我输出文件路径
```

常用命令参考：

```bash
pandoc input.md -o output.docx
pandoc input.md --toc -o output.docx
pandoc input.md --reference-doc=reference.docx -o output.docx
pandoc input.md --pdf-engine=xelatex -V geometry:margin=1in -o output.pdf
pandoc -f gfm -s input.md -o output.html
```

---

<a id="html-ppt"></a>
## html-ppt：制作可演示的 HTML PPT / Slides

作用：

- 制作浏览器里可直接演示的 HTML PPT、slides、deck、keynote 风格页面
- 适合科研汇报、技术分享、课程讲稿、项目周报、pitch deck、小红书图文
- 支持键盘翻页、主题切换、动画、演讲者模式、逐字稿、PNG 截图导出
- 更适合“漂亮、可演示、可网页打开”的 PPT，不是直接生成可编辑的 `.pptx`

当前环境注意点：

- skill 已安装在 `~/.codex/skills/html-ppt-skill`
- 触发名是 `html-ppt`，不是目录名 `html-ppt-skill`
- 输出通常是一个静态 HTML deck，例如 `index.html`
- 它自带 36 个主题、31 种单页布局、15 套完整 deck 模板
- 做演讲/分享/逐字稿时，优先使用 `presenter-mode-reveal` 模板

推荐主题：

- 科研汇报 / 论文展示：`academic-paper`、`editorial-serif`、`minimal-white`
- 技术分享 / 工程汇报：`tokyo-night`、`dracula`、`catppuccin-mocha`、`blueprint`
- 正式汇报 / 商业展示：`corporate-clean`、`swiss-grid`、`pitch-deck-vc`
- 小红书 / 图文分享：`xiaohongshu-white`、`soft-pastel`、`magazine-bold`

模板 1：根据主题制作一份科研汇报 HTML PPT

```text
Use html-ppt for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我制作一份中文科研汇报 HTML PPT。

基本信息：
- 主题：【填写主题】
- 面向观众：【导师 / 组会 / 同学 / 评审专家 / 其他】
- 页数：【例如 8-12 页】
- 风格：【例如 academic-paper / minimal-white / editorial-serif】
- 输出目录：【填写希望保存的目录】

要求：
1. 先给我确认大纲和每页标题
2. 再基于 html-ppt 的现有 full-deck 或 single-page 模板制作
3. 每页内容不要堆太满
4. 尽量加入流程图、对比表、时间线或方法结构图
5. 生成可直接用浏览器打开演示的 `index.html`
6. 最后告诉我生成文件路径和演示按键
```

模板 2：从已有 Markdown / 文稿生成 slides

```text
Use html-ppt for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请把下面这个文稿整理成 HTML PPT：
【填写 Markdown / 文稿路径】

要求：
1. 先提炼成适合演示的 slide 大纲
2. 每页只保留适合展示的关键信息
3. 详细解释和讲稿放到 notes，不要塞进页面正文
4. 风格使用【academic-paper / corporate-clean / tokyo-night / 其他】
5. 输出为静态 HTML deck，并告诉我如何打开和翻页
```

模板 3：制作带逐字稿的技术分享 PPT

```text
Use html-ppt for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要做一场技术分享，请用 `presenter-mode-reveal` 模板制作 HTML PPT。

分享信息：
- 主题：【填写主题】
- 听众：【工程师 / 研究生 / 课程学生 / 其他】
- 时长：【例如 20 分钟】
- 页数：【例如 10 页】
- 输出目录：【填写目录】

要求：
1. 每页写 150-300 字中文逐字稿，放在 notes 里
2. 页面上只放观众需要看的内容
3. 保留演讲者模式，方便按 `S` 打开当前页、下一页、讲稿和计时器
4. 生成后告诉我如何演示、如何打开讲稿窗口
```

模板 4：做一份小红书图文 / 视觉化卡片 deck

```text
Use html-ppt for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我制作一份小红书图文风格的 HTML slides：
- 主题：【填写主题】
- 页数：【例如 6-9 页】
- 风格：【xiaohongshu-white / soft-pastel / magazine-bold】
- 输出目录：【填写目录】

要求：
1. 内容口语化、结构清楚
2. 每页像一张可截图发布的图文卡片
3. 适合导出 PNG
4. 生成后告诉我如何预览和截图导出
```

演示按键参考：

```text
← / → / Space：翻页
F：全屏
S：打开演讲者模式
N：打开 notes
O：总览
T：切换主题
A：切换当前页动画
```

---

<a id="pptx"></a>
## pptx：制作和编辑可在 PowerPoint 里继续修改的 .pptx

作用：

- 创建真正的 PowerPoint `.pptx` 文件，而不是网页 HTML PPT
- 修改、合并、拆分、读取已有 `.pptx`
- 保留可编辑文本、图表、形状和备注，方便在 PowerPoint 里继续手动调整
- 适合必须提交 `.pptx` 文件的组会、答辩、课程汇报、项目展示

当前环境注意点：

- skill 已安装在 `~/.codex/skills/pptx`
- 触发名是 `pptx`
- 生成新 PPT 时通常会使用 `PptxGenJS`
- 这个 skill 要求做 QA：检查占位符、文字溢出、元素重叠、低对比度等问题
- 如果要把 `.pptx` 转成图片做视觉检查，可能还需要 LibreOffice、Poppler 等系统依赖

和 `html-ppt` 的区别：

- `html-ppt`：输出 `index.html + assets`，适合网页演示，视觉更灵活
- `pptx`：输出 `.pptx`，适合 PowerPoint 继续编辑和正式提交

<a id="pptx-templates"></a>
## pptx 常用模板合集：生成、改稿、项目理解、两阶段确认

<a id="pptx-from-scratch"></a>
### 模板 1：从零生成可编辑 `.pptx`

```text
Use pptx for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我制作一份可以在 PowerPoint 里继续编辑的 .pptx 文件。

基本信息：
- 主题：【填写主题】
- 面向观众：【导师 / 组会 / 同学 / 评审专家 / 其他】
- 页数：【例如 8-12 页】
- 风格：【正式学术 / 简洁科研 / 技术汇报 / 其他】
- 输出目录：【填写目录】

要求：
1. 输出真正的 `.pptx` 文件，不要只生成图片版 PPT
2. 保留可编辑文本、图表、形状和备注
3. 每页不要堆太满，避免纯文字页
4. 同时保留生成用的源文件，例如 `.js`
5. 生成后检查文字溢出、元素重叠、占位符残留和低对比度问题
6. 最后告诉我 `.pptx` 文件路径
```

<a id="pptx-from-project"></a>
### 模板 2：根据项目/实验文件夹生成可编辑 `.pptx`

```text
Use pptx for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请根据我当前的项目/实验文件夹，理解我正在做的工作，并制作一份可以在 PowerPoint 里继续编辑的 `.pptx`。

项目或实验目录：
【填写项目路径，例如 ~/projects/your-project】

面向观众：
【导师 / 组会 / 论文答辩 / 项目中期 / 其他】

页数和风格：
- 页数：【例如 8-12 页】
- 风格：【正式学术 / 简洁科研 / 技术汇报 / 其他】
- 输出目录：【填写目录】

请先读取并理解：
1. 项目目录结构
2. README / docs / notes / PROGRESS / EXPERIMENTS / logs / results 等说明文件
3. 关键脚本、配置文件和实验输出
4. 如果有论文草稿、Markdown 文稿或图表，也一起纳入

制作 PPT 时请包含：
1. 项目背景和研究问题
2. 方法或系统流程
3. 当前实验设置
4. 已有结果和关键发现
5. 当前问题、风险和下一步计划

要求：
1. 不要编造不存在的实验结果
2. 不确定的信息要标注为“待确认”，不要写成事实
3. 输出真正的 `.pptx` 文件，保留可编辑文本、图表、形状和备注
4. 尽量使用项目中的真实图表、表格或日志数据
5. 同时保留生成用的源文件，例如 `.js`
6. 生成后检查文字溢出、元素重叠、占位符残留和低对比度问题
7. 最后告诉我 `.pptx` 文件路径，以及你参考了哪些关键文件
```

<a id="pptx-from-template"></a>
### 模板 3：基于已有 PPT 模板改稿

```text
Use pptx for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请基于这个 PowerPoint 模板制作新 PPT：
【填写模板 .pptx 路径】

内容材料：
【填写 Markdown / 文稿 / 论文 / 大纲路径】

要求：
1. 尽量保留原模板的版式、配色和字体风格
2. 替换模板中的占位符内容
3. 保留可编辑文本和形状
4. 不要破坏母版、页眉页脚和页码
5. 生成新文件，不要覆盖原模板
6. 完成后检查是否还有占位符或文字溢出
```

<a id="pptx-two-stage"></a>
### 模板 4：先输出 PPT 内容稿，确认后再生成可编辑 `.pptx`

```text
Use pptx for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请先理解我的项目/实验，不要立刻生成 PPT 文件。
先输出一份标准的、适合后续生成 PPT 的内容稿，等我确认后，再根据确认后的内容稿生成可以在 PowerPoint 里继续编辑的 `.pptx`。

项目或实验目录：
【填写项目路径，例如 ~/projects/your-project】

补充材料：
- 论文草稿 / Markdown 文稿：【可选，填写路径】
- 实验结果 / 日志 / 表格：【可选，填写路径】
- 图片 / 图表 / 可视化结果：【可选，填写路径】
- 参考 PPT 模板 `.pptx`：【可选，填写路径】

面向观众：
【导师 / 组会 / 论文答辩 / 项目中期 / 其他】

目标页数：
【例如 8-12 页】

第一阶段：只输出 PPT 内容稿，不生成 `.pptx`
请先完成：
1. 读取并理解项目结构、README、配置、关键脚本、实验日志和结果文件
2. 总结这个项目/实验的研究问题、方法、实验设置、结果和下一步计划
3. 输出一份适合制作 PPT 的 Markdown 内容稿
4. 每页内容稿请包含：
   - 页码
   - 页面标题
   - 页面核心结论
   - 页面可见内容
   - 建议图表或视觉元素
   - 讲者备注
   - 数据来源或参考文件路径
5. 对不确定的信息标注“待确认”，不要编造不存在的实验结果

视觉模板选择：
1. 如果我提供了参考 `.pptx`，请先分析它的版式、配色和字体风格
2. 如果我没有提供参考 `.pptx`，请先给出 2-3 个适合该项目的 PPT 风格方案
3. 每个方案说明适合场景、优点和风险
4. 等我确认内容稿和视觉方案后，再进入第二阶段

第二阶段：经我确认后再生成 `.pptx`
在我明确回复“确认生成 PPT”之后，请：
1. 根据确认后的 Markdown 内容稿生成真正的 `.pptx`
2. 保留可编辑文本、图表、形状和备注
3. 尽量使用项目中的真实图表、表格或日志数据
4. 同时保留生成用的源文件，例如 `.js`
5. 生成后检查文字溢出、元素重叠、占位符残留和低对比度问题
6. 最后告诉我 `.pptx` 文件路径、源文件路径，以及参考了哪些关键文件
```

<a id="pptx-edit-existing"></a>
### 模板 5：修改已有 `.pptx`

```text
Use pptx for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请修改这个 PowerPoint 文件：
【填写 .pptx 路径】

修改要求：
1. 【写清楚要改哪些页、哪些内容】
2. 保持整体风格一致
3. 保留可编辑对象
4. 生成一个新版本，不要覆盖原文件
5. 修改后告诉我输出路径和改动摘要
```

<a id="pptx-read-summarize"></a>
### 模板 6：读取并总结 `.pptx`

```text
Use pptx for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请读取并总结这个 PowerPoint 文件：
【填写 .pptx 路径】

要求：
1. 提取每页标题和主要内容
2. 总结整体结构
3. 指出内容是否过密、逻辑是否清楚
4. 给出需要优先修改的页面
```

---

<a id="academic-paper"></a>
## academic-paper：论文写作与修稿

作用：

- 论文提纲
- 论文初稿
- 修稿
- 摘要
- 格式转换
- 引用检查

模板 1：先搭提纲

```text
Use academic-paper for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要写一篇论文，主题是：
【论文主题】

请先不要直接生成全文。
先按下面顺序工作：
1. 帮我确定论文类型和结构
2. 给出提纲
3. 说明每一节应该写什么
4. 标出我还缺哪些材料或证据
5. 等我确认后，再开始逐节起草
```

模板 2：直接起草

```text
Use academic-paper for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请根据下面的主题和目标直接起草论文初稿：
- 主题：【主题】
- 目标期刊/会议风格：【可选】
- 重点贡献：【可选】

要求：
1. 先给出结构
2. 再逐节起草
3. 全程中文
4. 不要虚构证据
```

模板 3：修稿

```text
Use academic-paper for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我已经有初稿了。
请你：
1. 先阅读并判断结构是否合理
2. 找出最弱的三部分
3. 给我一个修稿优先级列表
4. 再按优先级逐段帮我修改
```

模板 4：只写摘要

```text
Use academic-paper for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请只帮我写摘要，不要扩展全文。
输入材料如下：
【研究问题、方法、主要结果、贡献】

要求：
1. 先给中文版摘要
2. 再给英文版摘要
3. 保持学术论文风格
```

模板 5：只查引用/格式

```text
Use academic-paper for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请不要改正文逻辑。
只帮我检查：
1. 引用格式
2. 参考文献完整性
3. 章节结构与格式一致性
4. 哪些地方最容易在投稿时出问题
```

---

<a id="academic-paper-reviewer"></a>
## academic-paper-reviewer：模拟同行评审

作用：

- 模拟期刊/会议同行评审
- 给出总体判断
- 检查方法、贡献、逻辑、结构
- 可做 re-review

模板 1：完整模拟审稿

```text
Use academic-paper-reviewer to review this manuscript.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请把这篇稿子当作准备投稿的论文来审。
要求：
1. 从方法、贡献、结构、论证、引用这几个方面评审
2. 给出主要问题和次要问题
3. 给一个总体判断：接受 / 小修 / 大修 / 拒稿
4. 告诉我最应该优先修的三件事
5. 用中文输出，但保留学术评审风格
```

模板 2：只看方法学

```text
Use academic-paper-reviewer to review this manuscript.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请重点审查方法学部分：
1. 研究设计是否合理
2. 方法是否能支持结论
3. 数据与分析是否匹配
4. 是否存在明显的有效性风险
```

模板 3：修后复审

```text
Use academic-paper-reviewer in a re-review style.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

这是一篇修改后的稿子。
请重点检查：
1. 作者是否回应了关键审稿意见
2. 哪些问题仍未解决
3. 现在更接近“可接收”还是仍需大修
```

---

<a id="academic-pipeline"></a>
## academic-pipeline：研究到论文的全流程编排

作用：

- 研究 -> 写作 -> 完整性检查 -> 审稿 -> 修稿 -> 定稿
- 是一个编排器，不适合一上来就全自动跑到底

模板 1：从零开始

```text
Use academic-pipeline for this project.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我的目标是从研究到论文完整推进这个题目：
【题目】

请先不要一次性跑完整流程。
先告诉我：
1. 现在最适合从哪个阶段开始
2. 我已经具备哪些材料
3. 我还缺哪些关键输入
4. 第一阶段最应该做什么
```

模板 2：我已经有初稿

```text
Use academic-pipeline for this project.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我已经有一份论文草稿了。
请判断：
1. 我应该从 pipeline 的哪个阶段进入
2. 现在最需要先做完整性检查、审稿，还是修稿
3. 给我一个分阶段推进建议
```

模板 3：我已经收到审稿意见

```text
Use academic-pipeline for this project.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我已经收到审稿意见了。
请先判断：
1. 我现在应该从 revise、re-review 还是 final integrity 开始
2. 哪些意见最关键
3. 下一步流程应该怎么推进
```

---

<a id="nature-skills"></a>
## nature-skills：Nature / CNS 风格科研写作与发表工具包

作用：

- 这是 `Yuan1z0825/nature-skills` 仓库里的 Nature 风格科研工作流集合
- 不是单个 skill，而是一组面向论文阅读、润色、图表、引用、数据声明、审稿回复和论文转 PPT 的 skills
- 当前已全局安装 7 个子 skill：`nature-polishing`、`nature-reader`、`nature-paper2ppt`、`nature-figure`、`nature-citation`、`nature-data`、`nature-response`
- 实际文件已集中放在 `~/.codex/skills/nature-skills/`，顶层 `nature-*` 是软链接，用来保证 Codex 仍能直接识别和调用
- 更适合投稿前写作、精读论文、组会汇报、论文图表质量检查、审稿回复和 Nature/CNS 风格表达打磨

最简单选择：

- 润色英文论文段落：用 `nature-polishing`
- 整篇论文精读翻译：用 `nature-reader`
- 从论文做组会 PPTX：用 `nature-paper2ppt`
- 做投稿级科研图：用 `nature-figure`
- 给文本找 Nature/CNS 支撑文献：用 `nature-citation`
- 写数据可用性声明：用 `nature-data`
- 回复审稿意见：用 `nature-response`

模板：让 Codex 帮你选用哪个 Nature skill

```text
Use nature-skills as the workflow family for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。
请全程使用中文解释。
请严格按照最终选中的 `nature-*` skill 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

我的任务是：
【说明你的任务，例如：润色论文 introduction、把一篇论文做成组会 PPT、审稿意见回复、生成投稿级图表】

请先判断最适合使用哪个 nature-* skill，并说明原因。
然后给我一个最小可行执行流程。
如果需要我提供文件，请明确列出需要哪些文件。
```

---

<a id="nature-polishing"></a>
### nature-polishing：Nature 风格英文润色与结构重写

作用：

- 把中文或英文科研段落改成更接近 Nature / 高水平期刊的英文表达
- 不只是改语法，还会检查段落逻辑、读者顺序、论证结构和过度声明
- 适合处理 abstract、introduction、results、discussion、conclusion、title、methods 等论文文本

模板 1：中文科研段落改成 Nature 风格英文

```text
Use nature-polishing for this task.
请严格按照 `nature-polishing` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

请把下面这段中文科研内容改写成 Nature 风格的英文论文表达：
【粘贴中文段落】

要求：
1. 先判断这段属于 Introduction、Results、Discussion 还是 Abstract
2. 先修逻辑，再润色语言
3. 保持原意，不要虚构实验、结果、引用或贡献
4. 输出英文改写版本
5. 最后用中文说明主要修改了哪些逻辑和表达
```

模板 2：英文段落投稿级润色

```text
Use nature-polishing for this task.
请严格按照 `nature-polishing` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

请把下面英文段落润色成更适合高水平期刊投稿的表达：
【粘贴英文段落】

要求：
1. 保留技术含义和术语
2. 改善句间逻辑、信息顺序和学术语气
3. 减少口语化和 AI 味
4. 不要夸大结论
5. 输出 polished version 和 revision notes
```

---

<a id="nature-reader"></a>
### nature-reader：整篇论文双语精读 Markdown

作用：

- 把 PDF、DOI、arXiv、网页或粘贴文本处理成完整论文阅读文件
- 默认输出带原文、中文翻译、来源位置、图表对应关系的 `paper.md`
- 适合精读论文，不适合只要摘要或几条 bullet 的场景

模板：整篇论文生成双语精读文件

```text
Use nature-reader for this task.
请严格按照 `nature-reader` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

请把下面这篇论文做成完整的双语 Markdown 精读文件：
论文来源：
【PDF 路径 / DOI / arXiv 链接 / 论文网页】

输出要求：
1. 保留论文原始结构和段落顺序
2. 每个重要段落给出原文和中文翻译
3. 保留图表标题，并尽量放在相关正文附近
4. 给每个段落保留页码或来源锚点
5. 输出为 paper.md
6. 不要只做摘要，不要压缩成关键词笔记
```

---

<a id="nature-paper2ppt"></a>
### nature-paper2ppt：从论文生成中文 Nature 风格 PPTX

作用：

- 从论文 PDF、预印本、论文文本、摘要、图注或阅读笔记生成中文 PPTX
- 适合 journal club、组会、论文分享、导师汇报
- 输出目标是真实 `.pptx`，不是只给大纲
- 会围绕论文科学论证主线选图、写中文内容和 speaker notes

模板：从论文生成组会 PPTX

```text
Use nature-paper2ppt for this task.
请严格按照 `nature-paper2ppt` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

请根据下面这篇论文制作中文组会汇报 PPTX：
论文来源：
【PDF 路径 / DOI / arXiv 链接 / 论文网页 / 阅读笔记路径】

汇报信息：
- 面向观众：导师 / 课题组
- 页数：建议 8-12 页，必要时你可以调整
- 输出位置：【填写输出文件夹】
- 风格：Nature-style academic presentation

要求：
1. 先识别论文类型、核心问题、方法主线和关键证据
2. 只选择真正支撑故事线的图表，不要机械搬运全部图
3. 生成可继续编辑的 .pptx
4. 用中文写 slide 内容和讲稿备注
5. 最后做轻量检查，并告诉我 PPTX 路径
```

---

<a id="nature-figure"></a>
### nature-figure：Nature / 高水平期刊投稿级科研图

作用：

- 用 Python 或 R 制作、修改、审查投稿级科研图
- 适合多 panel 图、统计图、热图、森林图、图片板、机制图组合等
- 这个 skill 有一个硬规则：开始画图前必须明确你选择 `Python` 还是 `R`
- 如果你没指定后端，它会先问 `Python or R?`

模板 1：用 Python 生成投稿级图

```text
Use nature-figure for this task.
请严格按照 `nature-figure` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

后端选择：Python。

请根据下面的数据和目标制作投稿级科研图：
- 数据路径：【CSV / Excel / JSON / 结果文件路径】
- 图的核心结论：【一句话说明这张图要证明什么】
- 期望图类型：【柱状图 / 折线图 / 热图 / 散点图 / 多 panel 图】
- 输出位置：【文件夹路径】

要求：
1. 先给出 figure contract：核心结论、证据链、panel 设计、导出格式
2. 使用 Python 全流程生成，不要切换到 R
3. 导出 SVG/PDF/PNG 或 TIFF，优先保留可编辑矢量格式
4. 检查字体、配色、标签、图例、统计标注和可读性
```

模板 2：用 R 生成投稿级图

```text
Use nature-figure for this task.
请严格按照 `nature-figure` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

后端选择：R。

请根据下面的数据和目标制作投稿级科研图：
- 数据路径：【CSV / Excel / RDS / 结果文件路径】
- 图的核心结论：【一句话说明这张图要证明什么】
- 期望图类型：【ggplot2 图 / heatmap / patchwork 多 panel】
- 输出位置：【文件夹路径】

要求：
1. 先给出 figure contract
2. 使用 R 全流程生成，不要切换到 Python 画图
3. 优先使用 ggplot2、patchwork、ComplexHeatmap 等 R 工具
4. 导出适合投稿的 PDF/SVG/PNG/TIFF
```

---

<a id="nature-citation"></a>
### nature-citation：Nature / CNS 支撑文献与引用导出

作用：

- 把论文段落拆成可引用的 claim，然后寻找 Nature Portfolio、Science family、Cell Press 等范围内的支撑文献
- 会区分强支撑、部分支撑、背景支撑和不建议引用
- 可导出 EndNote/RIS/Zotero RDF 等参考文献管理器格式
- 适合补 Nature/CNS 方向支撑文献，不适合随便找几篇相关论文糊上去

模板：给段落自动找支撑文献

```text
Use nature-citation for this task.
请严格按照 `nature-citation` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

请为下面这段论文文字寻找 Nature / CNS 及其子刊范围内的支撑文献：
【粘贴段落】

范围要求：
1. 优先 Nature Portfolio、Science family、Cell Press
2. 时间范围：【例如 2018-2026】
3. 每句话或每个 claim 都要判断是否真的被文献支持
4. 区分强支撑、部分支撑、背景支撑、不建议引用
5. 输出中文解释
6. 如果可以，请同时导出 RIS 或 EndNote 可导入格式
```

---

<a id="nature-data"></a>
### nature-data：Data Availability 与 FAIR 数据可用性声明

作用：

- 写作或审查 Nature 风格 Data Availability statement
- 帮你规划数据仓库、数据 DOI、访问限制、原始数据、处理后数据、补充数据和 FAIR 元数据
- 适合投稿前检查数据可用性，不适合直接分析数据结果

模板：生成数据可用性声明

```text
Use nature-data for this task.
请严格按照 `nature-data` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

请帮我为论文准备 Nature 风格 Data Availability statement。

论文信息：
- 目标期刊：【期刊名，如果还没定就写 Nature-family】
- 数据类型：【图像 / 文本 / 传感器 / 模型输出 / benchmark / 代码结果等】
- 数据是否公开：【公开 / 部分公开 / 受限 / 暂无 DOI】
- 仓库或链接：【如 Zenodo、Figshare、GitHub、OSF、机构库等】

要求：
1. 先列出缺失信息
2. 建议合适的数据仓库和标识符策略
3. 写出可直接放进论文的英文 Data Availability
4. 用中文说明哪些地方还需要我确认
```

---

<a id="nature-response"></a>
### nature-response：Nature 审稿意见逐点回复

作用：

- 根据 editor decision、reviewer comments、修改说明生成逐点回复
- 强调每条意见都要保留、编号、分类、回应、映射到稿件修改位置
- 适合 major revision、minor revision、revise-and-resubmit、审稿回复草稿审查

模板：生成逐点审稿回复

```text
Use nature-response for this task.
请严格按照 `nature-response` 的 `SKILL.md` 完整工作流执行，不要只按本模板摘要执行。

请帮我准备 Nature 风格的逐点审稿回复。

输入材料：
1. Editor decision：
【粘贴编辑意见】

2. Reviewer comments：
【粘贴审稿意见】

3. 我的修改说明：
【粘贴已做或计划做的修改】

要求：
1. 先拆分并编号所有 editor 和 reviewer 意见
2. 判断每条意见的类型、严重程度和需要的行动
3. 不要编造实验、图号、行号或结果
4. 对缺失信息标记 AUTHOR_INPUT_NEEDED
5. 输出英文逐点回复草稿
6. 最后用中文列出风险和我还需要补充的信息
```

---

<a id="research-writing"></a>
## research-writing：科研写作 Prompt 库

作用：

- 这是一个“写作提示词库型 skill”
- 覆盖翻译、润色、逻辑检查、相关工作、摘要、审稿回复、基金申请等
- 更适合把它当作“写作工种工具箱”

模板 1：中译英学术表达

```text
Use research-writing for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我需要把下面这段中文科研内容翻译并润色成学术英文：
【中文内容】

要求：
1. 保持原意
2. 语言符合论文风格
3. 不要过度扩写
4. 如果术语可能有歧义，请指出
```

模板 2：英文润色

```text
Use research-writing for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请把下面这段英文改成更自然、更像正式论文的表达：
【英文段落】

要求：
1. 不改变原意
2. 提高逻辑清晰度
3. 减少 AI 味和口语感
4. 保留学术写作风格
```

模板 3：文献综述

```text
Use research-writing for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请基于以下文献材料，帮我写一段相关工作综述：
【文献摘要或笔记】

要求：
1. 不要只是堆文献
2. 要按主题或方法脉络组织
3. 最后指出现有工作的不足和空白
```

模板 4：摘要写作

```text
Use research-writing for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请根据以下研究信息帮我生成摘要：
- 研究问题：……
- 方法：……
- 主要结果：……
- 贡献：……

请输出：
1. 中文摘要
2. 英文摘要
```

模板 5：回复审稿意见

```text
Use research-writing for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我收到了审稿意见，请帮我写正式的回复。
输入包括：
1. 审稿意见
2. 我的修改说明

要求：
1. 语气专业、克制
2. 按点回复
3. 对无法完全修改的地方给出合理解释
```

模板 6：基金 / 研究计划

```text
Use research-writing for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要写研究计划或基金申请中的研究方案部分。
请根据以下内容帮我组织成正式学术文本：
【研究背景、目标、方法、预期贡献】
```

---

<a id="awesome-ai-research-writing"></a>
## awesome-ai-research-writing：写作工具索引与路线参考

作用：

- 这是一个参考/index skill
- 适合用来“找工具、比路线、看有哪些写作 agent 工作流”
- 不适合当执行型主 skill

模板 1：找适合当前需求的工具路线

```text
Use awesome-ai-research-writing as a reference skill.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我的需求是：
【例如：论文写作、文献综述、审稿回复、科研画图、related work】

请帮我：
1. 从这个索引里找出最相关的工具或工作流
2. 按“最适合我现在用 / 可选备选 / 先不用”分类
3. 告诉我各自适合什么场景
```

模板 2：比较写作 agent 路线

```text
Use awesome-ai-research-writing as a reference skill.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我比较这个索引里和“论文写作工作流”最相关的几种方案：
1. 它们分别适合什么人
2. 哪些偏写作，哪些偏研究
3. 哪些更适合我这种 VS Code + WSL + codex 场景
```

---

<a id="openai-docs"></a>
## openai-docs：查 OpenAI 官方文档

作用：

- 查 OpenAI 官方最新文档
- 选模型
- 看 GPT-5.4 升级建议
- 看 Responses API / Codex / Agents SDK / Realtime API

模板 1：查官方文档

```text
Use openai-docs for this question.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我想了解：
【问题】

请只参考 OpenAI 官方文档，
并告诉我：
1. 最相关的官方页面
2. 关键结论
3. 如果有版本差异，请说明
```

模板 2：选模型

```text
Use openai-docs for model selection.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我的场景是：
【例如：代码生成 / 学术写作 / 多 agent / 长上下文 / 图像理解】

请根据 OpenAI 官方文档告诉我：
1. 最适合的模型
2. 备选模型
3. 为什么这样选
```

模板 3：升级配置

```text
Use openai-docs for this upgrade question.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我当前想升级到 GPT-5.4 或调整 Codex 相关配置。
请根据官方文档告诉我：
1. 应该改什么
2. 有哪些兼容性风险
3. 推荐的 reasoning 设置是什么
```

---

<a id="imagegen"></a>
## imagegen：生成或编辑图片

作用：

- 生成图片
- 修改已有图片
- 做封面、插图、示意图、海报、视觉草图

模板 1：生成新图

```text
Use imagegen to create an image for this project.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要的图片用途是：
【例如：论文封面图 / 方法示意图 / 海报配图 / 网页头图】

要求：
1. 风格：……
2. 主题元素：……
3. 配色：……
4. 尺寸或比例：……
5. 输出为适合直接使用的位图图片
```

模板 2：改现有图

```text
Use imagegen to edit an existing image.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要修改这张图：
【说明图像或提供路径/上下文图像】

请做这些修改：
1. ……
2. ……
3. 保留原图中的……
4. 输出一个新版本，不要覆盖原图
```

模板 3：学术示意图

```text
Use imagegen to create a clean academic-style illustration.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请生成一张适合论文或 PPT 的方法示意图，
要求：
1. 结构清晰
2. 不要花哨
3. 适合学术汇报
4. 重点突出【核心流程/模块】
```

---

<a id="gpt-image"></a>
## gpt-image：GPT Image 2 科研 PPT 视觉素材生成

作用：

- 使用 GPT Image 2 / OpenAI 图片模型生成高质量视觉素材
- 专门适合做 PPT 封面背景、章节页背景、方法框架图、科研信息图、视觉摘要
- 可以和 `pptx` skill 搭配：`gpt-image` 负责“好看”，`pptx` 负责“可编辑”
- 不建议把整份 PPT 全做成图片；重要文字、实验表格、指标和结论应保留为 PowerPoint 可编辑元素

安装位置：

- `~/.codex/skills/gpt-image`
- 参考 prompt：`~/.codex/skills/gpt-image/references/research-ppt-prompts.md`
- 兜底生成脚本：`~/.codex/skills/gpt-image/scripts/generate.py`

使用前配置：

```bash
export OPENAI_API_KEY="你的 key"
export OPENAI_BASE_URL="你的中转站 base url，可选"
```

如果你想长期使用本地私有配置，可以在自己的机器上创建私有 env 文件：

```bash
~/.codex/gpt-image.env
```

里面可以保存 GPT Image 2 的 `OPENAI_API_KEY / OPENAI_BASE_URL / GPT_IMAGE_MODEL`。不要把这个文件内容发给别人，也不要提交到 GitHub。

模板 1：给已有科研 PPT 做视觉升级

```text
Use gpt-image and pptx for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请先理解我的项目/实验内容，再帮我重做一版更好看的组会汇报 PPT。

输入信息：
- 项目文件夹：【项目路径】
- 旧 PPT 或参考模板：【PPT 路径】
- 输出位置：【输出文件夹】
- 面向观众：导师 / 组会
- 页数：【页数】

要求：
1. 先用 gpt-image 设计 1 套视觉方向，包括封面、方法页、结果页的视觉风格
2. 视觉方向确认后，再用 pptx 生成可编辑的 .pptx
3. 不要把整页文字做成图片，标题、表格、指标、结论必须能在 PowerPoint 里继续编辑
4. 生成的图片素材统一放入 PPT 项目文件夹的 assets/gpt-image 目录
5. 最后告诉我 PPT 文件路径、素材路径、哪些内容可编辑
```

模板 2：先生成 PPT 风格板，确认后再做完整 PPT

```text
Use gpt-image for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我想做一份更高级的中文科研组会 PPT。

主题：
【例如：VLN / NavCoT 路线选择与 stop-memory 实验进展】

请先只生成视觉风格方案，不要直接做完整 PPT：
1. 封面背景 prompt
2. 内容页背景 prompt
3. 方法框架图 prompt
4. 结果页视觉 prompt
5. 每种 prompt 说明适合放在哪一类页面

风格要求：
- 学术、现代、干净、有设计感
- 不要卡通，不要花哨，不要生成假 logo
- 给文字和表格留空白区域
- 重要文字后续由 pptx skill 以可编辑文本叠加

等我确认风格后，再切换到 pptx 生成可编辑 PPT。
```

模板 3：为 VLN / NavCoT 生成方法框架图素材

```text
Use gpt-image for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请给我的 VLN / NavCoT 项目生成一张 16:9 的方法框架图素材，用于 PPT。

图中表达：
1. candidate route pool
2. source-adaptive visual-language grounding
3. topology cleanup
4. hierarchical stop-memory / back-1 / back-2 correction

视觉要求：
- 学术汇报风格，白底，暖黄色、深黑、蓝灰色点缀
- 不要生成大量文字，不要生成假英文小字
- 给我留出可在 PPT 里叠加中文标签的位置
- 输出图片放在当前 PPT 项目的 assets/gpt-image 文件夹

生成后请告诉我：
1. 图片路径
2. 建议放在哪一页
3. PPT 上应该叠加哪些可编辑中文标签
```

模板 4：生成 PPT 封面背景

```text
Use gpt-image for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请生成一张适合中文科研组会 PPT 的 16:9 封面背景图。

主题：
【写主题，例如：视觉语言导航中的路线置信度瓶颈与 stop-memory 修正】

风格：
- 高级学术会议汇报
- 现代、克制、干净
- 白色/浅灰为主，暖黄色和蓝色作为强调
- 右侧可以有室内导航路径、房间图、路线图、节点图等抽象视觉
- 左侧留出大面积空白，用于后续放标题、姓名和日期

禁止：
- 不要生成学校 logo
- 不要生成真实论文截图
- 不要生成不可读的小字
- 不要把标题文字直接画进图片里
```

模板 5：用命令直接生成一张图

```bash
python ~/.codex/skills/gpt-image/scripts/generate.py \
  --model gpt-image-2 \
  --size 1536x864 \
  --output assets/gpt-image/cover.png \
  --prompt "Create a polished 16:9 academic presentation cover background about vision-language navigation..."
```

如果你的中转站不支持 `gpt-image-2`，可以把 `--model` 改成你的供应商支持的图片模型名。

---

<a id="gpt-image-2-style-library"></a>
## gpt-image-2-style-library：GPT Image 2 风格库与提示词方案

作用：

- 帮你先选 GPT Image 2 的视觉风格、案例方向和 prompt 结构
- 适合在真正生成图片前，先确定 PPT 的封面、方法页、结果页、瓶颈分析页应该长什么样
- 它本身不负责调用 API 生成图片，更像“风格导演 / prompt 设计师”
- 最推荐和 `gpt-image + pptx` 组合使用

安装位置：

- `~/.codex/skills/gpt-image-2-style-library`
- 已完整安装 `freestylefly/awesome-gpt-image-2` 原版 skill 子目录：`agents/skills/gpt-image-2-style-library`
- 原版风格参考：`~/.codex/skills/gpt-image-2-style-library/references/style-library.md`
- 原版示例资产：`~/.codex/skills/gpt-image-2-style-library/assets/city-life-system-map.png`
- 之前的手动版已备份到：`~/.codex/skills/gpt-image-2-style-library.manual-backup-20260510`

推荐组合：

```text
gpt-image-2-style-library -> gpt-image -> pptx
```

简单理解：

- `gpt-image-2-style-library`：先想清楚“应该做成什么风格”
- `gpt-image`：按确认的 prompt 生成图片素材
- `pptx`：把图片素材、可编辑文字、实验表格、指标合成 PowerPoint

模板 1：先给我的科研 PPT 选视觉风格

```text
Use gpt-image-2-style-library for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我想把我的中文科研组会 PPT 做得更高级。

主题：
【例如：VLN / NavCoT 路线选择、route-confidence 瓶颈与 stop-memory 实验进展】

面向观众：
导师 / 组会

请先不要生成图片，也不要生成 PPT。
请帮我：
1. 推荐 3 种适合这个主题的视觉风格
2. 每种风格说明适合哪些页面
3. 给出配色建议
4. 给出每种风格的 GPT Image 2 prompt 初稿
5. 最后推荐最适合我的一种

注意：
- 不要让图片模型生成中文文字
- 不要生成假 logo 或假论文截图
- 后续文字、实验表格、指标要用 pptx 做成可编辑元素
```

模板 2：风格确认后，交给 gpt-image 和 pptx 做完整 PPT

```text
Use gpt-image-2-style-library, gpt-image, and pptx for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请按下面流程帮我制作一份更好看的中文科研组会 PPT：

1. 先用 gpt-image-2-style-library 选择视觉风格，并给出封面、方法页、结果页、瓶颈页的 prompt
2. 等我确认风格后，用 gpt-image 生成必要图片素材
3. 最后用 pptx 生成可编辑的 .pptx

我的项目/实验文件夹：
【项目路径】

参考 PPT 模板：
【参考 PPT 路径】

输出位置：
【输出文件夹】

要求：
- 图片素材放在 assets/gpt-image
- 标题、表格、指标、结论都必须能编辑
- 不要整页变成一张不可编辑截图
- 最后告诉我 PPT 文件路径、素材路径、哪些页面用了 GPT Image 2 图
```

模板 3：专门给 VLN / NavCoT 生成风格方案

```text
Use gpt-image-2-style-library for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请为我的 VLN / NavCoT 组会汇报设计一套 GPT Image 2 视觉风格方案。

页面类型：
1. 封面：视觉语言导航 / 室内路线图 / 实验进展
2. 方法页：candidate route pool -> visual grounding -> topology cleanup -> stop-memory
3. 结果页：EXP-189 / EXP-194 / EXP-222 / EXP-234 clean result
4. 瓶颈页：route-confidence 选择器无法稳定迁移
5. 下一步计划页：stop-confidence 和更强 grounding

请输出：
1. 推荐总风格名称
2. 调色板
3. 每页应该用什么视觉元素
4. 每页对应的 GPT Image 2 prompt
5. 哪些内容必须留给 PowerPoint 可编辑文本
```

模板 4：只优化某一页的视觉

```text
Use gpt-image-2-style-library for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我只想优化 PPT 的这一页：
【说明页面，例如：方法框架页 / 实验结果页 / 瓶颈分析页】

当前页面问题：
【例如：太白、太简陋、没有视觉焦点、表格太普通】

请帮我：
1. 推荐 2-3 个视觉重做方向
2. 告诉我哪个最适合科研组会
3. 写出最终可交给 gpt-image 的 prompt
4. 告诉我后续在 pptx 里应该叠加哪些可编辑文字
```

---

<a id="find-skills"></a>
## find-skills：查找更多可安装 skills

作用：

- 当你不知道“有没有某种 skill”时，用它来找
- 适合查新的技能、工作流、模板或工具型 skill
- 背后依赖 `npx skills find`

模板 1：按需求找 skill

```text
Use find-skills for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我想找能解决这个需求的 skill：
【你的需求】

请帮我：
1. 搜索相关 skills
2. 列出最值得关注的 3-5 个
3. 说明它们各自适合什么场景
4. 如果某个 skill 很值得装，告诉我安装命令
```

模板 2：找某一类 skill

```text
Use find-skills for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我找和以下主题相关的 skills：
1. 网页浏览 / 浏览器自动化
2. 文献调研
3. 科研代码管理
4. 论文写作

请按“最推荐 / 可选 / 不建议”分类。
```

---

<a id="agent-browser"></a>
## agent-browser：真实浏览器自动化

作用：

- 用真实 Chromium/Chrome 会话做浏览器自动化
- 打开网页、点按钮、填表单、截图、提取文本、登录、管理标签页
- 适合“像真人一样操作网页”

当前状态：

- `agent-browser` CLI 已经在你的环境里可用
- 命令路径：`/usr/bin/agent-browser`

模板 1：打开网页并提取内容

```text
Use agent-browser for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请用真实浏览器完成以下任务：
1. 打开这个网站：【网址】
2. 找到与【主题】最相关的内容
3. 提取关键信息
4. 如果页面结构复杂，请用截图或结构化方式告诉我你看到了什么
```

模板 2：自动化点网页 / 填表单

```text
Use agent-browser for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请像真实用户一样操作网页：
1. 打开：【网址】
2. 找到【按钮 / 输入框 / 表单】
3. 完成【搜索 / 点击 / 填写 / 提交】
4. 告诉我最终结果
```

模板 3：登录后网页操作

```text
Use agent-browser for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我操作这个需要登录的网站：
1. 打开目标网站
2. 如果需要我登录，请明确告诉我在哪一步停下
3. 登录完成后继续执行页面操作
4. 最后提取结果或截图给我
```

---

<a id="web-access"></a>
## web-access：更强的网页搜索与登录态访问

作用：

- 比普通搜索/抓取更强
- 适合登录态网站、动态渲染网站、社交平台内容、复杂网页交互
- 强调使用真实 Chrome + CDP

当前状态：

- skill 已安装
- 依赖检查通过 Node
- 但你还需要先在 Chrome 里开启 remote debugging 才能真正用起来

你要先做这件事：

1. 打开 Chrome
2. 访问：`chrome://inspect/#remote-debugging`
3. 勾选：`Allow remote debugging`

然后这个 skill 才会完整可用。

模板 1：增强网页访问

```text
Use web-access for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要访问并操作这个网页：
【网址或平台名】

要求：
1. 如果普通网页抓取不够，请直接使用真实浏览器方式
2. 尽量获取真实页面内容，而不是摘要
3. 如果需要登录，请明确告诉我
4. 最后把提取到的信息整理给我
```

模板 2：动态页面 / 社交平台内容提取

```text
Use web-access for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请帮我获取这个平台上的内容：
【平台名 / 页面地址 / 目标内容】

要求：
1. 优先获取真实页面内容
2. 如果页面是动态渲染，请等待加载完成
3. 如果内容在图片或卡片里，请尽量提取结构化信息
4. 最后总结结果并告诉我信息来源
```

模板 3：登录态网页任务

```text
Use web-access for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我需要你在登录态环境下完成网页任务：
【任务描述】

请按下面方式工作：
1. 先判断是否必须登录
2. 如果必须登录，明确停下来告诉我
3. 登录完成后继续执行
4. 最后返回结果，不要只停留在页面浏览层面
```

---

<a id="skill-installer"></a>
## skill-installer：安装新的 Codex skills

作用：

- 从 GitHub 仓库安装 skill
- 安装 curated / experimental skills
- 适合你以后扩充技能库

模板 1：装 GitHub skill

```text
Use skill-installer to install a skill from GitHub.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

目标仓库：
【GitHub 仓库地址】

目标路径：
【仓库里的具体 skill 目录，如果有的话】

请安装到我的 ~/.codex/skills 目录，
并在完成后告诉我：
1. 装到了哪个文件夹
2. 这个 skill 应该怎么触发
3. 是否需要重启 codex
```

模板 2：列出现有可装 skill

```text
Use skill-installer to list skills I can install.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

请先列出适合我当前科研/写作/代码工作流的 skill，
并标注哪些已经安装、哪些还没安装。
```

---

<a id="skill-creator"></a>
## skill-creator：创建或改造 skill

作用：

- 设计一个新的 Codex skill
- 改造已有工作流成 skill
- 适合把你的常用流程固化下来

模板 1：创建新 skill

```text
Use skill-creator to design a new skill for me.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要做的 skill 功能是：
【描述功能】

请帮我：
1. 先设计 skill 的定位
2. 说明 name 和 description 应该怎么写
3. 设计 SKILL.md 结构
4. 告诉我是否需要 scripts / references / assets
```

模板 2：把现有流程改成 skill

```text
Use skill-creator for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我现在有一套固定工作流，想把它改造成 Codex skill：
【描述流程】

请帮我：
1. 拆成 skill 的结构
2. 写出推荐的 SKILL.md 框架
3. 告诉我哪些内容应该放正文，哪些应该放 references
```

---

<a id="plugin-creator"></a>
## plugin-creator：创建 Codex 插件骨架

作用：

- 创建本地 Codex plugin 骨架
- 生成 `.codex-plugin/plugin.json`
- 可加 marketplace 配置

模板 1：创建基础插件

```text
Use plugin-creator for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要创建一个 Codex 插件，名称是：
【插件名】

请帮我：
1. 生成最小插件骨架
2. 告诉我它放在哪个文件夹
3. 说明接下来我应该改哪些占位字段
```

模板 2：创建完整插件骨架

```text
Use plugin-creator for this task.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

我要创建一个 Codex 插件，名称是：
【插件名】

请按完整开发需求生成：
1. 基础 plugin.json
2. skills/
3. hooks/
4. scripts/
5. assets/
6. marketplace 配置（如果合适）
```

---

<a id="non-callable-dirs"></a>
## 非直接调用目录说明

下面这些目录目前不是独立的“可直接调用 skill”：

- `academic-research-common`
  - 作用：给 `deep-research / academic-paper / academic-paper-reviewer / academic-pipeline` 提供共享依赖
- `research-start-codex-guide`
  - 作用：第一套科研代码 skills 的本地说明文件
- `shared`
  - 作用：链接到 `academic-research-common/shared` 的共享依赖入口

这些目录不用直接在 `codex` 里点名调用。

---

## 最后给你的最简起手式

如果你今天就要开始在科研代码仓库里工作，先复制这个：

```text
Use research-progress-tracker for this repo.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。
同时遵循 karpathy-guidelines。

请先读取当前项目状态，并告诉我：
1. 这个项目现在做到哪一步
2. 最近关键改动是什么
3. 还缺哪些进度/实验记录文件
4. 下一步最值得优先推进的任务是什么

然后如果我确认某个任务，再切换到 research-task-executor。
```

如果你今天要补文献或准备写论文，先复制这个：

```text
Use deep-research to investigate this topic.
请严格按照本模板中点名的所有 skill 的 SKILL.md 完整工作流执行，模板只用于说明我的任务输入，不要替代原 skill 方法。

研究主题：
【你的主题】

请先帮我澄清研究问题、梳理关键文献、找出研究空白。
等研究方向明确后，再切换到 academic-paper。
```
