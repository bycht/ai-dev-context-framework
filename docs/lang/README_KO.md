<div align="center">

# 🧰 AI Development Context Framework

### *코딩 Agent를 위한 명세, 가드레일, 프로젝트 메모리.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-프로젝트-구조) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-설치) [![Edition](https://img.shields.io/badge/Edition-Full-2563EB)](#-에디션-선택) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Project%20Files-3%20to%209-A855F7)](#-생성되는-파일) [![Guardrails](https://img.shields.io/badge/Guardrails-locked%20zones-EF4444)](#-설계-원칙) [![Triage](https://img.shields.io/badge/Triage-self--maintaining-0D9488)](#빠른-트리아지-헤더) [![Sync](https://img.shields.io/badge/Sync-bash%20script-F97316?logo=gnubash&logoColor=white)](../../scripts/sync-skills.sh)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;코딩 Agent가 세션이 바뀔 때마다 제품 의도, 아키텍처 선택, 작업 맥락을 잃어버리나요?<br>
📚 &nbsp;작은 프로젝트에는 가벼운 구성이, 큰 프로젝트에는 지속 가능한 명세와 인수인계가 필요한가요?<br>
🔒 &nbsp;승인이 필요한 결정을 보호하면서도 Agent가 진행 상황을 자유롭게 관리하기를 원하나요?

</td></tr>
</table>

### ✨ 제품 논의를 코딩 Agent를 위한 살아 있는 맥락 시스템으로 바꾸세요.

**논의 → 명세화 → 초기화 → 구축 → 맥락 유지**

<br>

[🧩 에디션](#-에디션-선택) · [✨ 주요 내용](#-세-가지-skill-하나의-프레임워크) · [🗺 워크플로](#-워크플로) · [📦 파일](#-생성되는-파일) · [⚡ 설치](#-설치) · [🚀 사용법](#-사용법) · [🛡 원칙](#-설계-원칙) · [🎬 예시](#-chatlens-예시) · [📂 구조](#-프로젝트-구조) · [📌 참고 사항](#-참고-사항)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 에디션 선택

| | **Full** | **[Lite](../../lite/docs/lang/README_KO.md)** |
|---|---|---|
| Skills | `spec-gen`, `project-init`, `readme-craft` | `spec-gen-lite`, `project-init-lite` |
| 프로젝트 파일 | 핵심 파일 3개, 트리거에 따라 최대 9개 | 핵심 파일 3개 |
| 작업 모델 | 우선순위 대기열, 트리아지 헤더, Issue, 결정, 인수인계 | `[S/M/L/XL]` 크기를 사용하는 단계 대기열 |
| 적합한 용도 | 여러 모듈, 장기 프로젝트, 여러 세션, 팀 인수인계 | 집중된 개인 프로젝트, 프로토타입, 짧은 제공 주기 |
| 설치 원본 | [`skills/`](../../skills/) | [`lite/skills/`](../../lite/skills/) |

두 에디션은 모두 이 저장소에 있습니다. 겹치는 두 쌍의 Skill 트리거를 명확하게 유지하도록 하나의 코딩 환경에는 한 에디션만 설치하세요.

---

## ✨ 세 가지 Skill, 하나의 프레임워크

| Skill | 입력 | 출력 | 워크플로에서의 위치 |
|-------|------|------|----------------------|
| [`spec-gen`](../../skills/spec-gen/) | 제품 논의와 제약 | 구조화된 `SPEC.md` | 첫 단계: 제품 정의 |
| [`project-init`](../../skills/project-init/) | 기존 `SPEC.md` | 프로젝트 안내 및 관리 파일 | 두 번째: 코딩 환경 준비 |
| [`readme-craft`](../../skills/readme-craft/) | 저장소 사실과 독자 | 다듬어진 프로젝트 `README.md` | 독립 실행: 프로젝트를 공개적으로 설명 |

핵심 개발 경로에서는 `spec-gen` 다음에 `project-init`을 사용합니다. `readme-craft`는 같은 저장소에 포함된 독립적인 문서화 Skill입니다.

---

## 🗺 워크플로

```mermaid
flowchart LR
    A([제품 논의]) --> B[spec-gen]
    B --> C[SPEC.md]
    C --> D[project-init]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    D -. 필요할 때 .-> G[ARCHITECTURE · SCHEMA · DESIGN]
    E --> H([코딩 Agent])
    F --> H
    G --> H
    H -. 첫 Issue .-> I[ISSUES.md]
    H -. 첫 의사 결정 .-> J[DECISIONS.md]
    H -. 세션 간 인수인계 .-> K[PROGRESS.md]
    H --> L([맥락을 유지하며 구축])

    M([저장소 사실]) --> N[readme-craft]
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

`project-init`은 SPEC을 읽고 프로젝트에 필요한 구조의 규모를 결정합니다. 또한 자연어 유지 관리 규칙을 `CLAUDE.md`에 기록합니다. 이 규칙을 따르는 Agent는 실제 첫 트리거가 발생할 때 상태를 담는 파일을 만들 수 있습니다. 이 동작을 강제하는 런타임 훅은 없습니다.

---

## 📦 생성되는 파일

### 핵심 파일

| 파일 | 출처 | 목적 |
|------|------|------|
| `SPEC.md` | `spec-gen` | 제품 범위, 모듈, 제약, 데이터 요구 사항, MVP 경계 |
| `CLAUDE.md` | `project-init` | Agent 진입점, 권한, 저장소 지도, 자동화 규칙 |
| `TODO.md` | `project-init` | 우선순위 대기열과 집중된 현재 작업 섹션 |

### SPEC에서 필요하다고 판단될 때 추가

| 파일 | 트리거 | 목적 |
|------|--------|------|
| `ARCHITECTURE.md` | 기능 모듈 3개 이상 | 시스템 구조, 의존성, 인터페이스, 데이터 흐름 |
| `SCHEMA.md` | 데이터베이스 또는 복잡한 데이터 모델 | 엔터티, 필드, 제약, 인덱스, 마이그레이션 |
| `DESIGN.md` | 사용자 인터페이스 | 시각 시스템, 컴포넌트, 흐름, 상태, 반응형 동작 |

### 개발 중 생성

| 파일 | 첫 트리거 | 목적 |
|------|-----------|------|
| `ISSUES.md` | 버그, 기술 문제, 제한 사항 또는 미해결 질문 | 상태와 모듈 ID를 포함한 구조화된 Issue 추적 |
| `DECISIONS.md` | 기술 또는 아키텍처 선택 | 의사 결정 기록, 제외한 선택지, 가역성 수준 |
| `PROGRESS.md` | 첫 세션 간 인수인계 | 현재 단계, 방해 요소, 마일스톤, 재시작 지점 |

프레임워크는 3개 파일로 시작해 최대 9개까지 늘어날 수 있습니다. 추가 파일마다 구체적인 트리거가 있습니다.

---

## ⚡ 설치

다음 지침은 Full 에디션을 설치합니다. 핵심 파일 3개 구성을 사용하려면 [Lite 설치 안내](../../lite/docs/lang/README_KO.md#-설치)를 확인하세요.

Claude Code에 다음 문장을 전달하세요.

> 대상 범위에서 관리 대상 Full 및 Lite Skill 디렉터리 5개를 제거한 다음 `https://github.com/bycht/ai-dev-context-framework/tree/main/skills`에서 세 가지 Full Skills를 모두 설치하세요.

<details>
<summary><b>🛠️ 직접 설치</b></summary>

<br>

저장소를 복제합니다.

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

Claude Code에 전역으로 설치하고 관리 대상 Lite Skills를 정리합니다.

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh full
```

현재 프로젝트에 설치하고 관리 대상 Lite Skills를 정리합니다.

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/skills/* .claude/skills/
```

</details>

설치 후 새로운 Claude Code 턴을 시작해 Skill 인덱스를 새로 고치세요.

이 저장소를 개발할 때는 포함된 동기화 스크립트가 현재 `skills/` 디렉터리를 `~/.claude/skills/`로 복사합니다.

```bash
bash scripts/sync-skills.sh full
```

동기화 스크립트는 관리 대상 Full 및 Lite Skill 디렉터리 5개를 제거한 뒤 선택한 Full 에디션을 복사합니다. 관련 없는 전역 Skills는 그대로 유지됩니다. 실행 전에 스크립트와 대상 경로를 검토하세요.

다른 AI 코딩 도구에서도 Markdown 지침과 템플릿을 직접 사용할 수 있습니다. Skill 검색과 호출 문법은 호스트에 따라 다릅니다.

---

## 🚀 사용법

### 1. 논의를 SPEC으로 전환

```text
/spec-gen
```

자연어로 요청할 수도 있습니다.

> Turn our product discussion into a structured SPEC.

`spec-gen`은 제품 개요, 기능 모듈, 비기능 요구 사항, 데이터 요구 사항, 기술 제약, MVP 범위, 용어집을 포함하는 `SPEC.md`를 작성합니다.

### 2. 프로젝트 맥락 초기화

```text
/project-init
```

`project-init`은 `SPEC.md`를 확인하고 핵심 파일을 만들며 조건부 파일을 평가하고 이후 개발을 위한 유지 관리 규칙을 삽입합니다.

### 3. 공개 프로젝트 안내 작성

```text
/readme-craft
```

검증된 저장소 사실을 바탕으로 명확한 공개 README가 필요할 때 `readme-craft`를 독립적으로 사용하세요.

---

## 🛡 설계 원칙

| 원칙 | 프레임워크 적용 방식 |
|------|----------------------|
| **LLM이 읽기 쉬운 구조** | 안정적인 제목, 명시적인 관계, 표, 일반 텍스트 규칙 |
| **프롬프트 수준 권한** | 잠금 영역과 생성 영역으로 워크플로가 Agent에 기대하는 변경 범위를 표시 |
| **진행과 의사 결정 분리** | 일상적인 진행은 빠르게 유지하고 제품 및 아키텍처 변경에는 승인 요구 |
| **복잡도에 따른 파일** | 작은 프로젝트는 가볍게 유지하고 명시적 신호에서 추가 파일 생성 |
| **제한된 문서 크기** | SPEC이 300줄을 넘으면 `docs/spec/`로 모듈 분할을 제안 |
| **결정론적 요약** | 개수, 모듈, ID, 날짜에서 상태 헤더를 다시 생성 |

### 잠금 영역과 생성 영역

생성 파일은 HTML 주석으로 경계를 표시합니다.

```markdown
<!-- 🔒 START 锁定区：规则 -->
Agent가 유지해야 하는 규칙
<!-- 🔒 END 锁定区：规则 -->

<!-- 🔓 START 生成区：项目内容 -->
Agent가 관리할 수 있는 프로젝트별 내용
<!-- 🔓 END 生成区：项目内容 -->
```

생성된 지침은 `SPEC.md`, `ARCHITECTURE.md`, `SCHEMA.md`, `DESIGN.md`, `DECISIONS.md`의 실질적인 변경 전에 사용자 확인을 요구합니다. `TODO.md`, `ISSUES.md`, `PROGRESS.md` 같은 진행 파일은 Agent의 일상적인 유지 관리를 전제로 합니다. 이러한 제어는 Markdown 규약이며 Agent의 준수에 따라 작동합니다.

### 빠른 트리아지 헤더

`TODO.md`, `ISSUES.md`, `PROGRESS.md`, `DECISIONS.md`는 기계적으로 계산된 간결한 상태 블록으로 시작합니다.

| 파일 | 헤더 초점 |
|------|-----------|
| `TODO.md` | 진행 중 개수, 백로그 분포, 다음 작업, 업데이트 날짜 |
| `ISSUES.md` | 활성 모듈, 첫 관련 항목, 상태 개수, MVP 방해 요소 |
| `PROGRESS.md` | 단계, 마일스톤 진행률, 방해 요소, 재시작 지점 |
| `DECISIONS.md` | 되돌릴 수 없는 결정, 개수, 업데이트 날짜 |

각 템플릿은 잠금 섹션에 재구성 알고리즘을 포함합니다. 본문을 변경한 뒤 Agent는 원본 항목에서 전체 헤더를 다시 계산합니다.

---

## 🎬 ChatLens 예시

[`examples/`](../../examples/) 디렉터리에는 가상의 B2B 대화 분석 제품 ChatLens를 위해 채운 전체 예시가 있습니다.

| 예시가 보여 주는 내용 | 중요한 맥락 |
|-----------------------|-------------|
| 프로젝트 파일 9개 전체 | 모든 템플릿을 보여 주기 위해 의도적으로 한꺼번에 생성 |
| 잠금 영역과 생성 영역 | 실제 문서에서의 권한 모델 |
| 트리아지 헤더와 알고리즘 | 상태 요약을 기계적으로 유지하는 방법 |
| 파일 간 참조 | 작업, Issue, 결정, 진행 상황의 연결 방식 |

실제 프로젝트는 트리거 규칙을 따릅니다. 작은 프로젝트는 `SPEC.md`, `CLAUDE.md`, `TODO.md`만 사용할 수 있습니다.

---

## 📂 프로젝트 구조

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

저장소에는 Skill, 재사용 가능한 템플릿, 완성된 예시, 개발자용 동기화 도우미가 들어 있습니다. 애플리케이션 런타임은 포함하지 않습니다.

---

## 📌 참고 사항

- `spec-gen`과 `project-init`이 핵심 프로젝트 워크플로를 구성합니다.
- `readme-craft`는 독립적인 README 작성 Skill입니다.
- [`lite/`](../../lite/docs/lang/README_KO.md)는 같은 저장소에서 관리하는 핵심 파일 3개 에디션입니다.
- Skill 트리거가 겹치지 않도록 하나의 코딩 환경에는 Full 또는 Lite 에디션 중 하나만 설치하세요.
- `project-init`에는 기존의 완성된 `SPEC.md`가 필요합니다.
- 9개 파일로 구성된 ChatLens 세트는 쇼케이스이며 일반 출력은 프로젝트 복잡도에 맞춰 달라집니다.
- `scripts/sync-skills.sh full|lite`는 선택한 전역 Skills를 복사하기 전에 관리 대상인 다른 에디션을 정리합니다.
- 현재 저장소는 소스 Skill 폴더를 배포하며 패키지화된 `.skill` 릴리스를 제공하지 않습니다.

Issue와 Pull Request를 환영합니다.

---

<div align="center">

**제품 의도, 구현 맥락, 프로젝트 상태를 하나의 시스템에 유지하세요.**

<br>

**MIT License** © [bycht](https://github.com/bycht)

</div>
