<div align="center">

# 🪶 AI 开发上下文框架 Lite

### *用三个核心文件支撑聚焦的 AI 辅助开发。*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-项目结构) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-安装) [![Edition](https://img.shields.io/badge/Edition-Lite-2563EB)](#-选择-lite) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Core%20Files-3-A855F7)](#-三个核心项目文件) [![Skills](https://img.shields.io/badge/Skills-2-0D9488)](#-两个技能) [![Guardrails](https://img.shields.io/badge/Guardrails-7-EF4444)](#-设计原则) [![Task sizing](https://img.shields.io/badge/Task%20sizing-S%20to%20XL-F97316)](#任务工作量)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;新的开发会话开始后，编程 Agent 容易忘记产品边界？<br>
🪶 &nbsp;聚焦的个人项目暂时用不到九文件上下文系统？<br>
📏 &nbsp;任务看起来很小，执行后才发现跨越多个文件并消耗数小时？

</td></tr>
</table>

### ✨ 把产品讨论整理成一套三核心文件操作手册。

**讨论 → 规格化 → 初始化 → 每次完成一个带工作量标注的任务**

<br>

[🧩 版本](#-选择-lite) · [✨ 技能](#-两个技能) · [🗺 工作流](#-工作流) · [📦 文件](#-三个核心项目文件) · [⚡ 安装](#-安装) · [🚀 使用](#-使用) · [🛡 原则](#-设计原则) · [⬆️ 完整版](#full-edition) · [📂 结构](#-项目结构) · [📌 注意事项](#-注意事项)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 选择 Lite

Lite 是 [AI 开发上下文框架](../../../docs/lang/README_ZH.md)的轻量版本，保留一份需求文档、一份 Agent 指引和一份任务队列。

| | **Lite 版** | **[完整版](../../../docs/lang/README_ZH.md#-选择版本)** |
|---|---|---|
| 技能 | `spec-gen-lite`、`project-init-lite` | `spec-gen`、`project-init`、`readme-craft` |
| 项目文件 | 3 个核心文件 | 3 个核心文件，触发后最多扩展到 9 个 |
| 任务模型 | Phase 队列与 `[S/M/L/XL]` 工作量标注 | 带确定性分诊头的优先级队列 |
| 适合场景 | 聚焦的个人项目、原型与短周期交付 | 多模块、长期开发、多会话或团队交接 |

建议在一个开发环境中选择一套安装，让相近的技能触发词保持清晰。

---

## ✨ 两个技能

| 技能 | 输入 | 输出 | 在工作流中的位置 |
|------|------|------|------------------|
| [`spec-gen-lite`](../../skills/spec-gen-lite/) | 产品讨论与约束 | 结构化 `SPEC.md` | 第一步：定义产品 |
| [`project-init-lite`](../../skills/project-init-lite/) | 已存在的 `SPEC.md` | `CLAUDE.md` 与 `TODO.md` | 第二步：准备开发上下文 |

Lite 不包含应用运行时、后台服务或外部依赖。它依靠编程 Agent 读取并遵循 Markdown 指令来执行工作流。

---

## 🗺 工作流

```mermaid
flowchart LR
    A([讨论产品]) --> B[spec-gen-lite]
    B --> C[SPEC.md]
    C --> D[project-init-lite]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    E --> G([编程 Agent])
    F --> G
    G --> H[一个任务]
    H --> I[自测]
    I --> J[约束检查]
    J --> K[提交]
    K -. 下一个任务 .-> G
    K --> L([聚焦交付])

    style A fill:#FEF3C7,stroke:#F59E0B,stroke-width:2px,color:#000
    style B fill:#DBEAFE,stroke:#3B82F6,stroke-width:2px,color:#000
    style C fill:#EDE9FE,stroke:#8B5CF6,stroke-width:2px,color:#000
    style D fill:#DBEAFE,stroke:#3B82F6,stroke-width:2px,color:#000
    style E fill:#F1F5F9,stroke:#64748B,stroke-width:1px,color:#000
    style F fill:#F1F5F9,stroke:#64748B,stroke-width:1px,color:#000
    style G fill:#DCFCE7,stroke:#22C55E,stroke-width:2px,color:#000
    style H fill:#FFFBEB,stroke:#F59E0B,stroke-width:1px,color:#000
    style I fill:#F0FDFA,stroke:#14B8A6,stroke-width:1px,color:#000
    style J fill:#FEF2F2,stroke:#EF4444,stroke-width:1px,color:#000
    style K fill:#EEF2FF,stroke:#6366F1,stroke-width:1px,color:#000
    style L fill:#DCFCE7,stroke:#22C55E,stroke-width:2px,color:#000
```

[`WORKFLOW.md`](../../WORKFLOW.md) 提供需求整理、单任务执行、验证与 Phase 复盘的可直接使用提示词。

---

## 📦 三个核心项目文件

| 文件 | 来源 | 用途 |
|------|------|------|
| `SPEC.md` | `spec-gen-lite` | 产品概述、用户、模块、约束、数据需求与 MVP 边界 |
| `CLAUDE.md` | `project-init-lite` | Agent 行为、硬性约束、开发循环、代码规范与会话上下文 |
| `TODO.md` | `project-init-lite` | 带工作量标注的 Phase 队列和已完成任务记录 |

Lite 始终生成相同的三个核心文件。SPEC 超过 300 行时会提示在 `docs/spec/` 下增加模块文档，`SPEC.md` 继续作为导航入口。

---

## ⚡ 安装

把下面这句话交给 Claude Code：

> 先从目标范围删除框架管理的五个 Full／Lite 技能目录，再安装这个目录中的两个 Lite 技能：`https://github.com/bycht/ai-dev-context-framework/tree/main/lite/skills`。

<details>
<summary><b>🛠️ 手动安装</b></summary>

<br>

克隆仓库：

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

全局安装 Lite 版，并清理框架管理的 Full 技能：

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh lite
```

安装到当前项目，并清理框架管理的 Full 技能：

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/lite/skills/* .claude/skills/
```

</details>

安装后开启一个新的 Claude Code 回合，让技能索引刷新。其他 AI 编程工具可以直接使用两个 `SKILL.md`；技能发现方式和调用语法取决于宿主。

---

## 🚀 使用

### 1. 生成产品规格

```text
/spec-gen-lite
```

也可以直接描述：

> 把我们的产品讨论整理成 Lite 版 SPEC。

技能会先检查项目名、目标用户、核心模块、技术选择和 MVP 边界，再写入 `SPEC.md`。

### 2. 初始化三核心文件上下文

```text
/project-init-lite
```

技能读取 `SPEC.md`，写入 `CLAUDE.md`，并创建按 Phase 分组且每项带工作量标注的 `TODO.md`。

### 3. 让一个任务走完整个循环

```text
开始执行选定的 TODO 项。只处理这一项，更新 TODO.md，运行现有检查，对照 CLAUDE.md 核验结果，并报告改动文件。
```

当前任务完成检查后，再开始下一项。

---

## 🛡 设计原则

| 原则 | Lite 的处理方式 |
|------|-----------------|
| **固定上下文预算** | 项目保持三个主要文件 |
| **明确 MVP 边界** | `SPEC.md` 记录本版范围与暂缓内容 |
| **单任务聚焦** | 开发循环每次处理一个选定 TODO 项 |
| **工作量可见** | 每项任务标注 `[S]`、`[M]`、`[L]` 或 `[XL]` |
| **提示词级护栏** | `CLAUDE.md` 写入覆盖依赖、范围、顺序、密钥、错误、检查和提交的七条规则 |
| **大任务先复核** | `[L]` 任务适合先拆分；`[XL]` 必须拆分并让用户确认 |

### 任务工作量

| 标注 | 范围 | 典型耗时 | 处理方式 |
|------|------|----------|----------|
| `[S]` | 一项小改动 | 少于 30 分钟 | 直接执行 |
| `[M]` | 一项完整功能 | 30 分钟至 2 小时 | 直接执行 |
| `[L]` | 涉及多个文件或逻辑路径 | 2 至 4 小时 | 适合时先拆分 |
| `[XL]` | 跨模块工作 | 超过 4 小时 | 先拆分并申请确认 |

### 七条护栏

`project-init-lite` 会把以下规则写入生成的 `CLAUDE.md`：

1. 只添加 `SPEC.md` 中列出的依赖；新增依赖前先询问用户。
2. 用户批准范围更新前，保持 MVP 边界不变。
3. 按 `TODO.md` 记录的未完成顺序执行任务。
4. 不在源码中写入密钥、API Key 或敏感数据。
5. 为外部调用添加错误处理。
6. 每次改动后运行仓库现有的 lint 和测试命令。
7. 使用中文提交信息，格式为 `type(scope): description`。

锁定区标记与护栏属于 Markdown 约定，效果取决于编程 Agent 是否读取并遵循；仓库没有用于强制执行的运行时 Hook 或权限系统。

---

<a id="full-edition"></a>

## ⬆️ 何时使用完整版

项目需要以下能力时，可以转向[完整版](../../../docs/lang/README_ZH.md)：

- 使用独立文件记录架构、数据结构或界面决策
- 使用带状态流转和模块 ID 的结构化问题追踪
- 使用带可逆等级的决策记录
- 跨会话进度交接
- 为大型任务与问题集合提供确定性分诊头
- 使用可复用的 README 写作技能

现有 `SPEC.md` 可以继续使用。安装完整版技能，检查 SPEC，再运行 `project-init`，让完整工作流选择需要增加的上下文文件。

---

## 📂 项目结构

```text
lite/
├── README.md
├── WORKFLOW.md
├── docs/
│   └── lang/
│       └── README_*.md
└── skills/
    ├── spec-gen-lite/
    │   └── SKILL.md
    └── project-init-lite/
        └── SKILL.md
```

Lite 与主仓库共用根目录的 [`LICENSE`](../../../LICENSE)，内容仅包含指令与参考资料。

---

## 📌 注意事项

- 建议在一个开发环境中选择完整版或 Lite 版，让技能选择保持清晰。
- `project-init-lite` 需要一份已存在且内容完整的 `SPEC.md`。
- Lite 保持三个核心项目文件；大型 SPEC 可以增加 `docs/spec/` 模块文档。
- `scripts/sync-skills.sh lite` 会在全局安装 Lite 前清理框架管理的 Full 技能。
- 不同宿主对技能发现和斜杠命令的支持方式不同。
- 仓库提供源技能目录，没有发布打包后的 `.skill` Release。
- 在真实项目中使用前，请检查生成的需求、约束和任务。

Issue 和 Pull Request 统一提交到[主仓库](https://github.com/bycht/ai-dev-context-framework)。

---

<div align="center">

**让上下文足够轻，也足够明确。**

<br>

**MIT License** © [bycht](https://github.com/bycht)

</div>
