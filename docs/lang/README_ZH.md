<div align="center">

# 🧰 AI 开发上下文框架

### *为编程 Agent 准备规格、护栏与跨会话项目记忆。*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-项目结构) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-安装) [![Edition](https://img.shields.io/badge/Edition-Full-2563EB)](#-选择版本) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Project%20Files-3%20to%209-A855F7)](#-会生成哪些文件) [![Guardrails](https://img.shields.io/badge/Guardrails-locked%20zones-EF4444)](#-设计原则) [![Triage](https://img.shields.io/badge/Triage-self--maintaining-0D9488)](#-快速分诊头) [![Sync](https://img.shields.io/badge/Sync-bash%20script-F97316?logo=gnubash&logoColor=white)](../../scripts/sync-skills.sh)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;编程 Agent 在不同会话之间总会丢失产品意图、架构决策和任务上下文？<br>
📚 &nbsp;小项目需要轻量结构，大项目又需要可持续维护的规格与交接信息？<br>
🔒 &nbsp;希望 Agent 能自主维护进度，同时保护需要确认的关键决策？

</td></tr>
</table>

### ✨ 把产品讨论整理成一套持续演进的 AI 开发上下文框架。

**讨论 → 规格化 → 初始化 → 开发 → 维护上下文**

<br>

[🧩 版本](#-选择版本) · [✨ 亮点](#-三个技能一套框架) · [🗺 工作流](#-工作流) · [📦 文件](#-会生成哪些文件) · [⚡ 安装](#-安装) · [🚀 使用](#-使用) · [🛡 原则](#-设计原则) · [🎬 示例](#-示例chatlens) · [📂 结构](#-项目结构) · [📌 注意事项](#-注意事项)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 选择版本

| | **完整版** | **[Lite 版](../../lite/docs/lang/README_ZH.md)** |
|---|---|---|
| 技能 | `spec-gen`、`project-init`、`readme-craft` | `spec-gen-lite`、`project-init-lite` |
| 项目文件 | 3 个核心文件，触发后最多扩展到 9 个 | 3 个核心文件 |
| 任务模型 | 优先级队列、分诊头、问题、决策与交接 | Phase 队列与 `[S/M/L/XL]` 工作量标注 |
| 适合场景 | 多模块、长期开发、多会话或团队交接 | 聚焦的个人项目、原型与短周期交付 |
| 安装来源 | [`skills/`](../../skills/) | [`lite/skills/`](../../lite/skills/) |

两个版本位于同一仓库。建议在一个开发环境中选择一套安装，让两组相近的技能触发词保持清晰。

---

## ✨ 三个技能，一套框架

| 技能 | 输入 | 输出 | 在工作流中的位置 |
|------|------|------|------------------|
| [`spec-gen`](../../skills/spec-gen/) | 产品讨论与约束 | 结构化 `SPEC.md` | 第一步：定义产品 |
| [`project-init`](../../skills/project-init/) | 已存在的 `SPEC.md` | 项目指引与管理文件 | 第二步：准备开发上下文 |
| [`readme-craft`](../../skills/readme-craft/) | 仓库事实与目标读者 | 项目 `README.md` | 独立使用：向公众解释项目 |

核心开发链路先使用 `spec-gen`，再使用 `project-init`。`readme-craft` 是同一仓库内独立提供的文档技能。

---

## 🗺 工作流

```mermaid
flowchart LR
    A([讨论产品]) --> B[spec-gen]
    B --> C[SPEC.md]
    C --> D[project-init]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    D -. 按需 .-> G[ARCHITECTURE · SCHEMA · DESIGN]
    E --> H([编程 Agent])
    F --> H
    G --> H
    H -. 首个问题 .-> I[ISSUES.md]
    H -. 首个决策 .-> J[DECISIONS.md]
    H -. 跨会话交接 .-> K[PROGRESS.md]
    H --> L([带着上下文开发])

    M([仓库事实]) --> N[readme-craft]
    N --> O[README.md]

    style A fill:#FEF3C7,stroke:#F59E0B,stroke-width:2px,color:#000
    style B fill:#DBEAFE,stroke:#3B82F6,stroke-width:2px,color:#000
    style C fill:#EDE9FE,stroke:#8B5CF6,stroke-width:2px,color:#000
    style D fill:#DBEAFE,stroke:#3B82F6,stroke-width:2px,color:#000
    style E fill:#F1F5F9,stroke:#64748B,stroke-width:1px,color:#000
    style F fill:#F1F5F9,stroke:#64748B,stroke-width:1px,color:#000
    style G fill:#F8FAFC,stroke:#94A3B8,stroke-width:1px,stroke-dasharray:4 4,color:#000
    style H fill:#DCFCE7,stroke:#22C55E,stroke-width:2px,color:#000
    style I fill:#FEF2F2,stroke:#EF4444,stroke-width:1px,stroke-dasharray:4 4,color:#000
    style J fill:#FFFBEB,stroke:#F59E0B,stroke-width:1px,stroke-dasharray:4 4,color:#000
    style K fill:#F0FDF4,stroke:#22C55E,stroke-width:1px,stroke-dasharray:4 4,color:#000
    style L fill:#DCFCE7,stroke:#22C55E,stroke-width:2px,color:#000
    style M fill:#FEF3C7,stroke:#F59E0B,stroke-width:2px,color:#000
    style N fill:#DBEAFE,stroke:#3B82F6,stroke-width:2px,color:#000
    style O fill:#EDE9FE,stroke:#8B5CF6,stroke-width:2px,color:#000
```

`project-init` 会读取 SPEC，并判断项目需要多少结构。它还会把自然语言维护规则写入 `CLAUDE.md`。遵循这些规则的 Agent 可以在首次出现真实触发条件时创建状态文件；仓库没有负责强制执行的运行时 Hook。

---

## 📦 会生成哪些文件

### 核心文件

| 文件 | 来源 | 用途 |
|------|------|------|
| `SPEC.md` | `spec-gen` | 产品范围、模块、约束、数据需求与 MVP 边界 |
| `CLAUDE.md` | `project-init` | Agent 入口、权限约定、仓库地图与维护规则 |
| `TODO.md` | `project-init` | 带有当前任务聚焦区的优先级队列 |

### SPEC 出现对应信号时生成

| 文件 | 触发条件 | 用途 |
|------|----------|------|
| `ARCHITECTURE.md` | 至少三个功能模块 | 系统结构、依赖、接口与数据流 |
| `SCHEMA.md` | 存在数据库或复杂数据模型 | 实体、字段、约束、索引与迁移 |
| `DESIGN.md` | 存在用户界面 | 视觉系统、组件、流程、状态与响应式行为 |

### 开发过程中创建

| 文件 | 首次触发条件 | 用途 |
|------|--------------|------|
| `ISSUES.md` | 出现 Bug、技术问题、限制或待解问题 | 使用状态与模块 ID 的结构化问题追踪 |
| `DECISIONS.md` | 出现技术或架构选择 | 记录决策、未采纳方案与可逆程度 |
| `PROGRESS.md` | 第一次跨会话交接 | 当前阶段、阻塞、里程碑与续接位置 |

框架从三个文件开始，最多扩展到九个；每个新增文件都有明确触发条件。

---

## ⚡ 安装

本节安装完整版。如需三核心文件方案，请使用 [Lite 版安装说明](../../lite/docs/lang/README_ZH.md#-安装)。

把下面这句话交给 Claude Code：

> 先从目标范围删除框架管理的五个 Full／Lite 技能目录，再安装这个仓库中的三个 Full 技能：`https://github.com/bycht/ai-dev-context-framework/tree/main/skills`。

<details>
<summary><b>🛠️ 手动安装</b></summary>

<br>

克隆仓库：

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

全局安装到 Claude Code，并清理框架管理的 Lite 技能：

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh full
```

安装到当前项目，并清理框架管理的 Lite 技能：

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/skills/* .claude/skills/
```

</details>

安装完成后开启一个新的 Claude Code 回合，让技能索引刷新。

在本仓库内开发时，可以使用随附脚本把当前 `skills/` 目录同步到 `~/.claude/skills/`：

```bash
bash scripts/sync-skills.sh full
```

同步脚本会先删除框架管理的五个 Full／Lite 技能目录，再复制选定的完整版；其他全局技能保持不变。运行前请检查脚本和目标目录。

其他 AI 编程工具可以直接使用这些 Markdown 指令与模板。技能发现方式和调用语法取决于宿主。

---

## 🚀 使用

### 1. 把讨论整理成 SPEC

```text
/spec-gen
```

也可以直接说：

> 把我们的产品讨论整理成结构化 SPEC。

`spec-gen` 会写入 `SPEC.md`，涵盖产品概述、功能模块、非功能需求、数据需求、技术约束、MVP 范围和术语表。

### 2. 初始化项目上下文

```text
/project-init
```

`project-init` 会检查 `SPEC.md`、创建核心文件、判断条件文件，并写入后续开发使用的维护规则。

### 3. 创建公开项目指南

```text
/readme-craft
```

仓库需要一份基于已核验事实的公开 README 时，可以独立使用 `readme-craft`。

---

## 🛡 设计原则

| 原则 | 框架的处理方式 |
|------|----------------|
| **LLM 可读结构** | 使用稳定标题、明确关系、表格和纯文本规则 |
| **提示词层权限** | 锁定区与生成区说明工作流期望 Agent 修改哪些内容 |
| **过程与决策分离** | 日常进度可以快速推进，产品与架构变更需要确认 |
| **文件随复杂度扩展** | 小项目保持轻量，明确的信号出现后再增加文件 |
| **控制文档长度** | SPEC 超过 300 行时提醒按模块拆分到 `docs/spec/` |
| **确定性摘要** | 状态头根据数量、模块、ID 和日期重建 |

### 锁定区与生成区

生成文件通过 HTML 注释标明边界：

```markdown
<!-- 🔒 START 锁定区：规则 -->
Agent 需要保留的规则
<!-- 🔒 END 锁定区：规则 -->

<!-- 🔓 START 生成区：项目内容 -->
Agent 可以维护的项目内容
<!-- 🔓 END 生成区：项目内容 -->
```

生成出的指令要求 Agent 在实质性修改 `SPEC.md`、`ARCHITECTURE.md`、`SCHEMA.md`、`DESIGN.md` 和 `DECISIONS.md` 前获得用户确认。`TODO.md`、`ISSUES.md` 与 `PROGRESS.md` 用于日常维护。这些控制属于 Markdown 约定，执行效果依赖 Agent 遵循规则。

### 快速分诊头

`TODO.md`、`ISSUES.md`、`PROGRESS.md` 与 `DECISIONS.md` 开头都有一段紧凑、机械派生的状态块。

| 文件 | 头块重点 |
|------|----------|
| `TODO.md` | 进行中数量、待办分布、下一步、更新日期 |
| `ISSUES.md` | 活跃模块、首个相关条目、状态计数、MVP 阻塞 |
| `PROGRESS.md` | 阶段、里程碑进度、阻塞、续接位置 |
| `DECISIONS.md` | 不可逆决策、数量与更新日期 |

每份模板都在锁定区内写入重建算法。正文发生变化后，Agent 会根据源条目重新计算完整头块。

---

## 🎬 示例：ChatLens

[`examples/`](../../examples/) 目录提供了一套填充完成的 ChatLens 示例。ChatLens 是一个虚构的 B2B 对话分析产品。

| 示例展示的内容 | 重要背景 |
|----------------|----------|
| 九份项目文件 | 为了展示全部模板而集中提供 |
| 锁定区与生成区 | 权限约定在真实文档中的样子 |
| 分诊头与算法 | 状态摘要如何保持机械派生 |
| 跨文件引用 | 任务、问题、决策与进度如何连接 |

真实项目会遵循触发规则。小项目可能只使用 `SPEC.md`、`CLAUDE.md` 和 `TODO.md`。

---

## 📂 项目结构

```text
ai-dev-context-framework/
├── README.md
├── LICENSE
├── scripts/
│   └── sync-skills.sh
├── skills/
│   ├── spec-gen/
│   │   ├── SKILL.md
│   │   └── templates/SPEC.md.example
│   ├── project-init/
│   │   ├── SKILL.md
│   │   └── templates/*.md.example
│   └── readme-craft/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       │   ├── visual-system.md
│       │   └── verification.md
│       ├── scripts/validate_readme.py
│       └── templates/README.md.example
├── lite/
│   ├── README.md
│   ├── WORKFLOW.md
│   └── skills/
│       ├── spec-gen-lite/SKILL.md
│       └── project-init-lite/SKILL.md
└── examples/
    ├── SPEC.md
    ├── CLAUDE.md
    ├── TODO.md
    ├── ARCHITECTURE.md
    ├── SCHEMA.md
    ├── DESIGN.md
    ├── ISSUES.md
    ├── DECISIONS.md
    └── PROGRESS.md
```

仓库包含技能、可复用模板、一套完整示例和一个开发者同步脚本，不包含应用运行时。

---

## 📌 注意事项

- `spec-gen` 与 `project-init` 组成核心项目工作流。
- `readme-craft` 是独立的 README 写作技能。
- [`lite/`](../../lite/docs/lang/README_ZH.md) 是同一仓库内维护的三核心文件轻量版本。
- 建议在一个开发环境中选择完整版或 Lite 版，避免相近的触发词同时生效。
- `project-init` 需要一份已存在且内容完整的 `SPEC.md`。
- ChatLens 九文件集合用于展示；常规输出会随项目复杂度扩展。
- `scripts/sync-skills.sh full|lite` 会先清理另一套受管理版本，再复制选定的全局技能。
- 仓库当前提供源技能目录，没有发布打包后的 `.skill` Release。

欢迎提交 Issue 和 Pull Request。

---

<div align="center">

**让产品意图、实现上下文与项目状态留在同一套系统里。**

<br>

**MIT License** © [bycht](https://github.com/bycht)

</div>
