# Research Coding Handbook

[English handbook](README.md)

[00 — 总目录](docs/00-Table-of-Content.zh-CN.md) · [按任务查找：同步技能／更新技能／update skill](docs/00-Table-of-Content.zh-CN.md#task-index) · [双语横向 PDF](docs/print/00-Table-of-Content.zh-CN.pdf) · [英文目录](docs/00-Table-of-Content.md)。

打印目录的“章节／主题”栏占 32% 宽度，补充案例在所属章节下缩进显示。每页顶部保留 30 mm 空白，方便打孔装订。

总目录列出十篇主教程、第 01 章 Spyder 补充资料、第 03、08 章补充案例，章节标题链接到对应源文件。默认批量打印导出已包含本目录。

科研编程手册：记录从研究问题、数学模型到可靠代码、可复现实验和论文结果的实践方法。

本仓库用于积累科研中反复用到的编程经验、工作流程和模板，重点关注 Python / MATLAB、数值计算、优化与机器学习。目标是让研究过程有据可查，让代码可以维护，让结果能够复现。

> 当前状态：已有十篇指南（guides），涵盖 VS Code 运行与调试（另附 Spyder 补充资料）、Markdown 插图、Python 数据类型、GitHub 同步、dunder、组织创建、conda 环境、Python 类、Codex skills，以及 Python 导入、类型标注与解析，附可运行示例（runnable examples）及生成的图片。

## 工作环境（Workspace context）

| 项目（field） | 记录值（recorded value） |
| --- | --- |
| 设备（device） | `Legion T7 34IRZ8` |
| 对话名（conversation title） | `Locate research-coding-handbook` |

## 问题与示例（Questions and worked examples）

**01：在 VS Code 中运行与调试 Python 脚本**

- [主教程](docs/01-main-running-and-debugging.zh-CN.md)：选择解释器、运行脚本、断点、单步执行，以及调试输入的准备。
- [双语 PDF](docs/print/01-main-running-and-debugging.zh-CN.pdf) · [练习脚本](examples/10_python_annotations_and_parsing.py)。
- 第 2、3 节补充形参与实参、是否需要额外输入、固定测试输入、`launch.json` 参数，以及 `input()` 交互调试。
- **01-SI：Spyder 补充资料**
  - [双语指南](docs/01-SI-spyder.zh-CN.md) · [双语 PDF](docs/print/01-SI-spyder.zh-CN.pdf)。
  - [原运行示例](examples/01_spyder_function_inspection.py)：保留随机数据生成、局部变量、数组类型与形状的完整练习。

**问题 2：Markdown 中插入和管理图片**

> `.md` 文件中要插入截图（screenshot）或科研图（figure），怎样操作和组织图片文件比较方便？

- [阅读中文插图指南](docs/02-main-markdown-images.zh-CN.md)：相对路径（relative paths）、VS Code 插入与预览（preview）、显示宽度，以及双语共用图片的方法。
- [重新生成示例图](examples/02_plot_generated_data.py)：将两组随机数据对比图保存到 `docs/images/01-generated-data.png`。

**问题 3：Python 数据类型与 Case 1 利润方程**

> `float`、`tuple` 等数据类型（data types）有什么区别？如何查看变量类型、大小与可变性，并对应到 Case 1 方程？

- [阅读双语指南](docs/03-main-python-data-types.zh-CN.md)：主要内置类型、NumPy 数组、别名与复制，以及利润函数逐行解析。
- [运行示例](examples/03_python_data_types.py)：类型速查对象、四个利润情景和独立循环验证。
- [US Letter 英中双语 PDF](docs/print/03-main-python-data-types.zh-CN.pdf) · [双语打印 HTML](docs/print/03-main-python-data-types.zh-CN.html)。

- **Example 1：MO-book 生产计划——从公式到 Python 对象**
  - [英中对照技术学习报告](docs/03-example-01-mo-book-production.zh-CN.md) · [英文版](docs/03-example-01-mo-book-production.md)。
  - [US Letter 双语 PDF](docs/print/03-example-01-mo-book-production.zh-CN.pdf) · [双语打印 HTML](docs/print/03-example-01-mo-book-production.zh-CN.html)。
  - [可运行案例](examples/03_example_01_mo_book_production.py) · [验证脚本](examples/verify_03_example_01.py) · [运行记录](examples/results/03-example-01-mo-book-production-verification.json)。
  - 教材 LP，不是工厂 MILP 或滚动计划实现；讲解符号变量、字典、Series/DataFrame，并独立核对数值结果。

- **Example 2：Pyomo 批量生产计划——新手讲解**
  - [英文版](docs/03-example-02-lotsizing.md) · [英中双语版](docs/03-example-02-lotsizing.zh-CN.md) · [双语 PDF](docs/print/03-example-02-lotsizing.zh-CN.pdf)。
  - [可运行示例](examples/03_example_02_lotsizing.py) · [核验脚本](examples/verify_03_example_02.py) · [运行记录](examples/results/03-example-02-lotsizing-verification.json)。
  - 五期 MILP：库存平衡、大 M、索引变量与字典的区别、Debug Console 命令，以及独立核对的成本 22.63。

**04：GitHub 手动同步（Manual GitHub sync）**

- [2.3：将 GitHub 更新同步到本地](docs/04-main-github-manual-push.zh-CN.md#section-2-3)：PowerShell 操作步骤，以及可复制的 Codex／Claude Code 提示词。

- [3.3：用 .gitignore 忽略本地文件](docs/04-main-github-manual-push.zh-CN.md#section-3-3)：规则写法、核对命令，以及已被 Git 跟踪的文件如何处理。

- [双语指南](docs/04-main-github-manual-push.zh-CN.md) · [英中双语 PDF](docs/print/04-main-github-manual-push.zh-CN.pdf) · [双语打印 HTML](docs/print/04-main-github-manual-push.zh-CN.html)。包含在 VS Code 中打开 PowerShell、确认项目目录的逐步操作和缩略截图，可通过图注链接查看原尺寸图片。 另含 `git pull --ff-only` 的原文解释、快进与分叉示意，以及 `origin main` 的含义。 第 2 节解释“干净工作区”，第 3.1 节用操作表区分保存、暂存、提交和推送，并说明 VS Code 的暂存按钮。 第 2.2 节补充分叉后的合并、冲突处理和推送；第 3.2 节演示 `git add` 后填写一个或多个文件路径。 第 8 节记录后续练习：不用 AI，手动暂存、提交、推送并核对 GitHub。 新增章内目录、1.3 换电脑下载与 4.1 推送更新的 Codex / Claude Code 提示词；可执行命令框首行标明 PowerShell。 各主节末尾列出相关参考资料，文末保留完整参考资料汇总。

**05：Python 双下划线方法（Dunder methods）**

- [双语指南](docs/05-main-python-dunder.zh-CN.md)：特殊方法、利润容器与 `__name__` 入口判断。
- [运行示例](examples/05_dunder_methods.py) · [英中双语 PDF](docs/print/05-main-python-dunder.zh-CN.pdf) · [双语打印 HTML](docs/print/05-main-python-dunder.zh-CN.html)。

**06：创建 GitHub 组织（Organization）**

- [双语指南](docs/06-main-github-organization.zh-CN.md) · [英中双语 PDF](docs/print/06-main-github-organization.zh-CN.pdf) · [HTML](docs/print/06-main-github-organization.zh-CN.html)。
- 组织创建、仓库归属及三个插图占位（screenshot placeholders）。

**07：安装和使用 conda 环境（Environment）**

- [双语指南](docs/07-main-conda-environment.zh-CN.md) · [英中双语 PDF](docs/print/07-main-conda-environment.zh-CN.pdf) · [HTML](docs/print/07-main-conda-environment.zh-CN.html)。
- Windows 安装检查、创建环境、VS Code 解释器选择及三个插图占位。

**08：理解 Python 类与对象（Classes and objects）**

- [双语指南](docs/08-main-python-classes.zh-CN.md)：类、实例、`self`、初始化、属性、方法，以及各自保存数据的实验记录对象。
- [运行示例](examples/08_python_classes.py) · [英中双语 PDF](docs/print/08-main-python-classes.zh-CN.pdf) · [双语打印 HTML](docs/print/08-main-python-classes.zh-CN.html)。

- **08-01 · Example 1：属性、调用与打印**
  - [双语说明](<docs/08-01-Example 1 - Attributes and calls.zh-CN.md>) · [英文版](<docs/08-01-Example 1 - Attributes and calls.md>) · [双语 PDF](<docs/print/08-01-Example 1 - Attributes and calls.zh-CN.pdf>)。
  - [运行小例子](<examples/08-01-Example 1 - Attributes and calls.py>)：区分 `.value`、方法调用、`print(...)`，附 Pyomo 对照。

**09：Codex 技能入门**

- [第 09 章第 6 节：更新已经安装的技能](docs/09-main-codex-skills.zh-CN.md#update-installed-skill)：同步技能、更新技能、update skill；以 Research Coding Handbook 为例，比较来源、备份、更新安装副本、确认生效。

- [英中双语指南](docs/09-main-codex-skills.zh-CN.md)：以本机已安装的手册技能为例，说明什么是 skill、个人级／项目级／内置技能、六种内置技能用途，以及调用和安装方法。
- 包含可复制的 Codex 请求及简短排错表；安装示例未实际执行。
- [US Letter 英中双语 PDF](docs/print/09-main-codex-skills.zh-CN.pdf)。

**10：Python 导入、类型标注与解析**

- [英中双语指南](docs/10-main-python-imports-annotations-parsing.zh-CN.md)：WO Table 4 的导入、类型标注、Python 3.9 中的 `from __future__ import annotations`、dunder 名称及命令行解析。
- [运行小例子](examples/10_python_annotations_and_parsing.py)：只用标准库，打印检查结果，不创建文件或运行优化。
- 第 5 节解释 `__annotations__`、对象与模块的 `__name__`、dunder 命名及入口判断，并对比直接运行与导入。第 6 节附完整可运行代码，英文版、英中双语版及对应打印版均可直接阅读和复制。
- [US Letter 英中双语 PDF](docs/print/10-main-python-imports-annotations-parsing.zh-CN.pdf) · [双语打印 HTML](docs/print/10-main-python-imports-annotations-parsing.zh-CN.html)。
- [英文 PDF](docs/print/10-main-python-imports-annotations-parsing.pdf) · [英文打印 HTML](docs/print/10-main-python-imports-annotations-parsing.html)。

可复用的手册写作技能：[research-coding-handbook](skills/research-coding-handbook/SKILL.md)。技能提炼的是报告规范，不是整本手册或内部文档集合。安装为个人技能后，用 `$research-coding-handbook` 指定代码、保存位置和输出格式即可调用；调用不代表授权上传或 Git 推送。

## 打印版本（Print editions）

今后默认只生成 **US Letter（8.5 × 11 英寸）英中双语 PDF**，版式适合黑白打印。英文与双语 Markdown 仍同步维护。已发布的英文 PDF 和 HTML 保留，但不随日常更新自动重新生成。

运行 `python tools/export_print.py` 导出双语总目录、01–10 主教程、01-SI Spyder 补充资料、第 03 章 Example 1–2 和第 08 章 Example 1。只更新某一篇时，例如运行 `python tools/export_print.py docs/00-Table-of-Content.zh-CN.md`。导出器读取已有双语源文件，不负责翻译；HTML 仅作临时渲染文件，完成后删除。

使用已有且装有 Python-Markdown 的 Python 环境，以及 Chrome 或 Edge。样式表为 `tools/print.css`，PDF 输出到 `docs/print/`。`--bilingual` 仍兼容；仅在明确需要额外格式时，使用 `--english` 导出英文 PDF，或使用 `--html` 保留打印 HTML。

公开发布 PDF 前，检查嵌入链接是否包含本机路径。[PDF 链接脱敏工具](tools/sanitize_pdf_links.py) 使用 PyMuPDF，将仓库内文件链接替换为明确指定的 HTTPS 仓库地址。运行 `python tools/sanitize_pdf_links.py --help` 查看参数；工具输出独立 PDF，保留输入文件。

## 基本原则

- **先明确问题，再实现算法。** 写清研究目标、假设、变量、单位、约束和评价指标。
- **从最小可验证案例开始。** 优先用解析解、小规模算例或可靠基准检查实现，再扩展到完整问题。
- **保留可追溯的实验记录。** 将结果关联到代码版本、配置、数据来源、环境和运行命令。
- **区分事实与判断。** 分开记录论文原述、代码实现、实验观察和个人推断。
- **保留原始结果。** 数据处理与绘图由脚本完成；失败、不收敛和不可行的运行也应记录。
- **让文档跟随代码。** 重要假设、参数选择和实现偏差，应在相关代码或文档中说明。

## 内容规划

| 主题 | 计划整理的内容 |
| --- | --- |
| 项目组织 | 目录约定、命名、配置管理、脚本与 Notebook 的分工 |
| 环境与依赖 | Python / MATLAB 环境、版本记录、跨机器运行 |
| Git 工作流 | 提交粒度、分支、结果与代码版本的关联 |
| 数学到代码 | 公式核对、符号映射、单位、维度和假设检查 |
| 数值计算与优化 | 缩放、容差、初始化、导数检查、求解器状态与可行性验证 |
| 机器学习与代理模型 | 数据划分、预处理、基准模型、不确定性与评价指标 |
| 论文复现 | 提取实验条件、搭建基线、对照表格与分析差异 |
| 实验管理 | 参数扫描、随机性、日志、结果归档与失败分析 |
| 科研绘图与写作 | 图表生成、标注、导出，以及论文数字的来源追踪 |
| AI 辅助编程 | 提供上下文、限定修改范围、审查代码与验证结果 |

## 一次研究任务的工作流程

1. **定义问题**：写下要回答的问题、输入输出、成功标准和已知限制。
2. **核对来源**：记录论文、数据和参考实现；标明公式、参数及适用条件。
3. **建立基线**：跑通最小案例，检查单位、维度、边界条件和预期行为。
4. **实现与验证**：逐步增加复杂度，用有意义的检查验证关键性质与计算结果。
5. **开展实验**：保存配置和运行信息，按预先定义的指标比较结果。
6. **解释差异**：区分模型差异、实现差异、数值误差和随机波动；对未解释的问题保留记录。
7. **整理交付**：提供运行说明、结果摘要及生成图表的脚本，并写清结论的适用范围。

## 实验记录约定

每次需要保留或用于论文的实验，尽量记录：

- **目的与标识**：实验名称、时间、研究问题。
- **代码与环境**：Git 提交号、未提交修改、解释器和关键依赖版本；必要时记录硬件。
- **数据与配置**：数据来源、预处理、参数、随机种子及实际使用的配置。
- **运行方式**：工作目录、完整命令、预计或实际耗时。
- **数值状态**：退出状态、收敛信息、容差和约束残差等适用指标。
- **产出与判断**：原始输出、汇总指标、图表、观察到的现象及待核查问题。

随机种子只是复现记录的一部分；环境、数据、并行计算方式等也可能影响结果。比较算法时，应说明计算预算、终止条件和评价口径。

## 仓库结构（Repository structure）

`docs/` 已包含十篇指南，可运行脚本位于 `examples/`，共用图片放在 `docs/images/`；`templates/` 和 `references/` 为规划目录，尚未创建。英文与双语 Markdown、打印版和共享图片均纳入版本控制。原始内部推送指南继续仅保留在本地，仓库发布其脱敏版。

主教程使用 `NN-main-topic.md`，英中双语版使用 `NN-main-topic.zh-CN.md`。同主题的补充示例文档可沿用章节编号，例如 `01-example-topic.md`；该名称用于说明后续命名方式，目前尚未创建。`docs/print/` 内 HTML 和 PDF 与源文件同名，仅扩展名不同。可运行 Python 脚本继续放在 `examples/`。

```text
research-coding-handbook/
├── README.md
├── README.zh-CN.md                     # 中文目录（Chinese contents）
├── docs/
│   ├── 01-main-running-and-debugging.md
│   ├── 01-main-running-and-debugging.zh-CN.md
│   ├── 01-SI-spyder.md
│   ├── 01-SI-spyder.zh-CN.md
│   ├── 02-main-markdown-images.md
│   ├── 02-main-markdown-images.zh-CN.md
│   ├── 03-main-python-data-types.md
│   ├── 03-main-python-data-types.zh-CN.md
│   ├── 03-example-01-mo-book-production.md
│   ├── 03-example-01-mo-book-production.zh-CN.md
│   ├── 04-main-github-manual-push.md
│   ├── 04-main-github-manual-push.zh-CN.md
│   ├── 05-main-python-dunder.md
│   ├── 05-main-python-dunder.zh-CN.md
│   ├── 06-main-github-organization.md
│   ├── 06-main-github-organization.zh-CN.md
│   ├── 07-main-conda-environment.md
│   ├── 07-main-conda-environment.zh-CN.md
│   ├── 08-main-python-classes.md
│   ├── 08-main-python-classes.zh-CN.md
│   ├── 08-01-Example 1 - Attributes and calls.md
│   ├── 08-01-Example 1 - Attributes and calls.zh-CN.md
│   ├── 09-main-codex-skills.md
│   ├── 09-main-codex-skills.zh-CN.md
│   ├── 10-main-python-imports-annotations-parsing.md
│   ├── 10-main-python-imports-annotations-parsing.zh-CN.md
│   ├── print/                          # US Letter PDF 与打印 HTML
│   └── images/
│       └── 01-generated-data.png       # 双语共用（shared image）
├── examples/
│   ├── 01_spyder_function_inspection.py
│   ├── 02_plot_generated_data.py
│   ├── 03_python_data_types.py
│   ├── 03_example_01_mo_book_production.py
│   ├── verify_03_example_01.py
│   ├── 05_dunder_methods.py
│   ├── 08_python_classes.py
│   ├── 08-01-Example 1 - Attributes and calls.py
│   └── 10_python_annotations_and_parsing.py
├── tools/                              # 打印导出器与样式表
├── skills/                             # 可复用的手册写作技能源码
├── templates/                          # 规划：项目、实验、报告模板
└── references/                         # 规划：来源链接与阅读笔记
```

示例应说明依赖、运行方法和预期结果。大型数据与批量实验输出应单独管理，并在仓库中记录获取方式或存放位置。

## 使用与维护

遇到一个具体问题时，先形成可运行的小例子，再把可复用的方法整理成文档或模板。每篇笔记尽量包含：**问题背景、解决方法、验证依据、适用范围和参考来源**。

使用 AI 协助解释公式、生成代码、排查错误或整理文档时，应提供必要上下文，并核对关键公式、接口、引用及运行结果。涉及研究结论的判断，需要能追溯到原始来源或实际实验。

优先补充实际研究中已经验证、会反复使用的内容；未经验证的想法明确标记为待验证。
