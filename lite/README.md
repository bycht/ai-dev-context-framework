<div align="center">

# 🪶 AI Development Context Framework Lite

### *Three core files for focused AI-assisted development.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-project-structure) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-install) [![Edition](https://img.shields.io/badge/Edition-Lite-2563EB)](#-choose-lite) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Core%20Files-3-A855F7)](#-three-core-project-files) [![Skills](https://img.shields.io/badge/Skills-2-0D9488)](#-two-skills) [![Guardrails](https://img.shields.io/badge/Guardrails-7-EF4444)](#-design-principles) [![Task sizing](https://img.shields.io/badge/Task%20sizing-S%20to%20XL-F97316)](#task-sizing)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;Your coding Agent loses the product boundary when a new session starts?<br>
🪶 &nbsp;A nine-file context system feels heavy for a focused solo project?<br>
📏 &nbsp;Tasks look small until they expand across several files and hours of work?

</td></tr>
</table>

### ✨ Turn product discussion into a three-core-file operating manual.

**Discuss → specify → initialize → build one sized task at a time**

<br>

[🧩 Edition](#-choose-lite) · [✨ Skills](#-two-skills) · [🗺 Workflow](#-workflow) · [📦 Files](#-three-core-project-files) · [⚡ Install](#-install) · [🚀 Usage](#-usage) · [🛡 Principles](#-design-principles) · [⬆️ Full](#full-edition) · [📂 Structure](#-project-structure) · [📌 Notes](#-notes)

[**English**](README.md) · [**简体中文**](docs/lang/README_ZH.md) · [**Español**](docs/lang/README_ES.md) · [**Deutsch**](docs/lang/README_DE.md) · [**日本語**](docs/lang/README_JA.md) · [**Русский**](docs/lang/README_RU.md) · [**Português**](docs/lang/README_PT.md) · [**한국어**](docs/lang/README_KO.md)

</div>

---

## 🧩 Choose Lite

Lite is the compact edition of [AI Development Context Framework](../README.md). It keeps one requirements file, one Agent guide, and one task queue.

| | **Lite** | **[Full](../README.md#-choose-an-edition)** |
|---|---|---|
| Skills | `spec-gen-lite`, `project-init-lite` | `spec-gen`, `project-init`, `readme-craft` |
| Project files | 3 core files | 3 core files, up to 9 when triggered |
| Task model | Phase queue with `[S/M/L/XL]` sizing | Priority queue with deterministic triage headers |
| Best fit | Focused solo projects, prototypes, and short delivery cycles | Multi-module work, long projects, multiple sessions, or team handoffs |

Install one edition in a coding environment so overlapping Skill triggers remain clear.

---

## ✨ Two Skills

| Skill | Input | Output | Place in the workflow |
|-------|-------|--------|-----------------------|
| [`spec-gen-lite`](skills/spec-gen-lite/) | Product discussion and constraints | A structured `SPEC.md` | First: define the product |
| [`project-init-lite`](skills/project-init-lite/) | An existing `SPEC.md` | `CLAUDE.md` and `TODO.md` | Second: prepare the coding environment |

The Lite workflow has no application runtime, background service, or external dependency. Its behavior comes from Markdown instructions read and followed by the coding Agent.

---

## 🗺 Workflow

```mermaid
flowchart LR
    A([Discuss product]) --> B[spec-gen-lite]
    B --> C[SPEC.md]
    C --> D[project-init-lite]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    E --> G([Coding Agent])
    F --> G
    G --> H[One task]
    H --> I[Self-test]
    I --> J[Constraint check]
    J --> K[Commit]
    K -. next task .-> G
    K --> L([Focused delivery])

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

[`WORKFLOW.md`](WORKFLOW.md) provides copy-ready prompts for requirements, single-task execution, validation, and phase review.

---

## 📦 Three core project files

| File | Source | Purpose |
|------|--------|---------|
| `SPEC.md` | `spec-gen-lite` | Product overview, users, modules, constraints, data needs, and MVP boundary |
| `CLAUDE.md` | `project-init-lite` | Agent behavior, hard constraints, development loop, code conventions, and session context |
| `TODO.md` | `project-init-lite` | Phase-based queue with effort labels and a completed-task log |

Lite always generates the same three core files. A SPEC above 300 lines prompts additional module documents under `docs/spec/`, while `SPEC.md` remains the navigation entry point.

---

## ⚡ Install

Give Claude Code this line:

> Remove the five managed Full and Lite Skill directories from the target scope, then install both Lite Skills from `https://github.com/bycht/ai-dev-context-framework/tree/main/lite/skills`.

<details>
<summary><b>🛠️ Install manually</b></summary>

<br>

Clone the repository:

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

Install Lite globally for Claude Code and clean any managed Full Skills:

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh lite
```

Install Lite into the current project and clean any managed Full Skills:

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/lite/skills/* .claude/skills/
```

</details>

Start a new Claude Code turn after installation so the Skill index refreshes. Other AI coding tools can use the two `SKILL.md` files directly; discovery and invocation syntax depend on the host.

---

## 🚀 Usage

### 1. Generate the product specification

```text
/spec-gen-lite
```

Or ask naturally:

> Turn our product discussion into a Lite SPEC.

The Skill checks the project name, target users, core modules, technology choices, and MVP boundary before writing `SPEC.md`.

### 2. Initialize the three-core-file context

```text
/project-init-lite
```

The Skill reads `SPEC.md`, writes `CLAUDE.md`, and creates a phased `TODO.md` with an effort label on every item.

### 3. Run one task through the loop

```text
Start the selected TODO item. Work on this item only, update TODO.md, run the available checks, compare the result with CLAUDE.md, and report the changed files.
```

Continue with the next item after the current task has been checked.

---

## 🛡 Design principles

| Principle | Lite behavior |
|-----------|---------------|
| **Fixed context budget** | The project stays at three primary files |
| **Explicit MVP boundary** | `SPEC.md` records included and deferred scope |
| **One-task focus** | The development loop handles one selected TODO item at a time |
| **Effort visibility** | Every task receives an `[S]`, `[M]`, `[L]`, or `[XL]` label |
| **Prompt-level guardrails** | `CLAUDE.md` carries seven rules for dependencies, scope, task order, secrets, errors, checks, and commits |
| **Review before large work** | `[L]` work is a split candidate; `[XL]` work requires splitting and user confirmation |

### Task sizing

| Label | Scope | Typical duration | Handling |
|-------|-------|------------------|----------|
| `[S]` | One small change | Under 30 minutes | Execute directly |
| `[M]` | One complete feature | 30 minutes to 2 hours | Execute directly |
| `[L]` | Several files or logic paths | 2 to 4 hours | Split first when useful |
| `[XL]` | Cross-module work | Over 4 hours | Split first and ask for approval |

### Seven guardrails

`project-init-lite` places these rules in the generated `CLAUDE.md`:

1. Add only dependencies listed in `SPEC.md`; ask before adding another one.
2. Keep the MVP boundary unchanged until the user approves a scope update.
3. Follow the unfinished order recorded in `TODO.md`.
4. Keep secrets, API keys, and sensitive data out of source files.
5. Add error handling around external calls.
6. Run the repository's available lint and test commands after a change.
7. Use Chinese commit messages in `type(scope): description` format.

The locked labels and guardrails are Markdown conventions. They depend on the coding Agent reading and following the instructions; no runtime hook or permission system enforces them.

---

<a id="full-edition"></a>

## ⬆️ Move to the Full edition

Move to the [Full edition](../README.md) when the project needs any of these capabilities:

- Architecture, schema, or interface decisions in dedicated files
- Structured issue tracking with state transitions and module IDs
- Decision records with reversibility levels
- Cross-session progress handoffs
- Deterministic triage headers for larger task and issue sets
- A reusable README-writing Skill

The existing `SPEC.md` remains useful. Install the Full Skills, review the SPEC, and run `project-init` to generate the additional context selected by the Full workflow.

---

## 📂 Project structure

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

The Lite edition shares the repository's root [`LICENSE`](../LICENSE). It contains instructions and reference material only.

---

## 📌 Notes

- Install either the Full or Lite edition in one coding environment to keep Skill selection clear.
- `project-init-lite` expects an existing, complete `SPEC.md`.
- Lite keeps three core project files; a large SPEC can add module documents under `docs/spec/`.
- `scripts/sync-skills.sh lite` cleans the managed Full Skills before a global Lite install.
- Host support for Skill discovery and slash commands varies.
- The repository distributes source Skill folders and does not publish packaged `.skill` releases.
- Review generated requirements, constraints, and tasks before using them in a real project.

Issues and pull requests belong in the [main repository](https://github.com/bycht/ai-dev-context-framework).

---

<div align="center">

**Keep the context small enough to use and explicit enough to trust.**

<br>

**MIT License** © [bycht](https://github.com/bycht)

</div>
