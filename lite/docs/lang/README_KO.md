<div align="center">

# 🪶 AI Development Context Framework Lite

### *집중적인 AI 지원 개발을 위한 핵심 파일 3개.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-프로젝트-구조) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-설치) [![Edition](https://img.shields.io/badge/Edition-Lite-2563EB)](#-lite-선택) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Core%20Files-3-A855F7)](#-핵심-프로젝트-파일-3개) [![Skills](https://img.shields.io/badge/Skills-2-0D9488)](#-두-가지-skill) [![Guardrails](https://img.shields.io/badge/Guardrails-7-EF4444)](#-설계-원칙) [![Task sizing](https://img.shields.io/badge/Task%20sizing-S%20to%20XL-F97316)](#작업-크기)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;새 세션이 시작될 때 코딩 Agent가 제품 경계를 잃어버리나요?<br>
🪶 &nbsp;집중된 개인 프로젝트에 9파일 컨텍스트 시스템이 무겁게 느껴지나요?<br>
📏 &nbsp;작아 보이던 작업이 여러 파일과 몇 시간의 작업으로 커지나요?

</td></tr>
</table>

### ✨ 제품 논의를 세 가지 파일로 구성된 운영 설명서로 바꾸세요.

**논의 → 명세화 → 초기화 → 크기를 지정한 작업을 하나씩 구축**

<br>

[🧩 에디션](#-lite-선택) · [✨ Skills](#-두-가지-skill) · [🗺 워크플로](#-워크플로) · [📦 파일](#-핵심-프로젝트-파일-3개) · [⚡ 설치](#-설치) · [🚀 사용법](#-사용법) · [🛡 원칙](#-설계-원칙) · [⬆️ Full](#full-edition) · [📂 구조](#-프로젝트-구조) · [📌 참고 사항](#-참고-사항)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 Lite 선택

Lite는 [AI Development Context Framework](../../../docs/lang/README_KO.md)의 간결한 에디션입니다. 요구 사항 파일 하나, Agent 안내 하나, 작업 대기열 하나를 유지합니다.

| | **Lite** | **[Full](../../../docs/lang/README_KO.md#-에디션-선택)** |
|---|---|---|
| Skills | `spec-gen-lite`, `project-init-lite` | `spec-gen`, `project-init`, `readme-craft` |
| 프로젝트 파일 | 핵심 파일 3개 | 핵심 파일 3개, 트리거에 따라 최대 9개 |
| 작업 모델 | `[S/M/L/XL]` 크기를 사용하는 단계 대기열 | 결정론적 트리아지 헤더를 사용하는 우선순위 대기열 |
| 적합한 용도 | 집중된 개인 프로젝트, 프로토타입, 짧은 제공 주기 | 여러 모듈, 장기 프로젝트, 여러 세션, 팀 인수인계 |

겹치는 Skill 트리거를 명확하게 유지하도록 하나의 코딩 환경에는 한 에디션만 설치하세요.

---

## ✨ 두 가지 Skill

| Skill | 입력 | 출력 | 워크플로에서의 위치 |
|-------|------|------|----------------------|
| [`spec-gen-lite`](../../skills/spec-gen-lite/) | 제품 논의와 제약 | 구조화된 `SPEC.md` | 첫 단계: 제품 정의 |
| [`project-init-lite`](../../skills/project-init-lite/) | 기존 `SPEC.md` | `CLAUDE.md`와 `TODO.md` | 두 번째: 코딩 환경 준비 |

Lite 워크플로에는 애플리케이션 런타임, 백그라운드 서비스, 외부 의존성이 없습니다. 동작은 코딩 Agent가 읽고 따르는 Markdown 지침에서 나옵니다.

---

## 🗺 워크플로

```mermaid
flowchart LR
    A([제품 논의]) --> B[spec-gen-lite]
    B --> C[SPEC.md]
    C --> D[project-init-lite]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    E --> G([코딩 Agent])
    F --> G
    G --> H[작업 하나]
    H --> I[자체 테스트]
    I --> J[제약 확인]
    J --> K[커밋]
    K -. 다음 작업 .-> G
    K --> L([집중된 제공])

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

[`WORKFLOW.md`](../../WORKFLOW.md)는 요구 사항, 단일 작업 실행, 검증, 단계 검토에 바로 사용할 수 있는 프롬프트를 제공합니다.

---

## 📦 핵심 프로젝트 파일 3개

| 파일 | 출처 | 목적 |
|------|------|------|
| `SPEC.md` | `spec-gen-lite` | 제품 개요, 사용자, 모듈, 제약, 데이터 요구 사항, MVP 경계 |
| `CLAUDE.md` | `project-init-lite` | Agent 동작, 엄격한 제약, 개발 루프, 코드 규칙, 세션 맥락 |
| `TODO.md` | `project-init-lite` | 작업량 라벨과 완료 작업 로그가 있는 단계 기반 대기열 |

Lite는 항상 같은 핵심 파일 3개를 생성합니다. SPEC이 300줄을 넘으면 `docs/spec/` 아래에 추가 모듈 문서를 만들도록 제안하며 `SPEC.md`는 탐색 진입점으로 남습니다.

---

## ⚡ 설치

Claude Code에 다음 문장을 전달하세요.

> 대상 범위에서 관리 대상 Full 및 Lite Skill 디렉터리 5개를 제거한 다음 `https://github.com/bycht/ai-dev-context-framework/tree/main/lite/skills`에서 두 Lite Skills를 모두 설치하세요.

<details>
<summary><b>🛠️ 직접 설치</b></summary>

<br>

저장소를 복제합니다.

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

Claude Code에 Lite를 전역 설치하고 관리 대상 Full Skills를 정리합니다.

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh lite
```

현재 프로젝트에 Lite를 설치하고 관리 대상 Full Skills를 정리합니다.

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/lite/skills/* .claude/skills/
```

</details>

설치 후 새로운 Claude Code 턴을 시작해 Skill 인덱스를 새로 고치세요. 다른 AI 코딩 도구는 두 `SKILL.md` 파일을 직접 사용할 수 있습니다. 검색과 호출 문법은 호스트에 따라 다릅니다.

---

## 🚀 사용법

### 1. 제품 명세 생성

```text
/spec-gen-lite
```

자연어로 요청할 수도 있습니다.

> Turn our product discussion into a Lite SPEC.

Skill은 `SPEC.md`를 작성하기 전에 프로젝트 이름, 대상 사용자, 핵심 모듈, 기술 선택, MVP 경계를 확인합니다.

### 2. 3파일 맥락 초기화

```text
/project-init-lite
```

Skill은 `SPEC.md`를 읽고 `CLAUDE.md`를 작성하며, 모든 항목에 작업량 라벨이 있는 단계별 `TODO.md`를 생성합니다.

### 3. 하나의 작업을 루프로 실행

```text
Start the selected TODO item. Work on this item only, update TODO.md, run the available checks, compare the result with CLAUDE.md, and report the changed files.
```

현재 작업을 확인한 뒤 다음 항목으로 진행하세요.

---

## 🛡 설계 원칙

| 원칙 | Lite 동작 |
|------|-----------|
| **고정 맥락 예산** | 프로젝트를 주요 파일 3개로 유지 |
| **명시적인 MVP 경계** | `SPEC.md`에 포함 범위와 연기한 범위를 기록 |
| **한 작업에 집중** | 개발 루프는 선택한 TODO 항목 하나만 처리 |
| **작업량 가시성** | 모든 작업에 `[S]`, `[M]`, `[L]`, `[XL]` 중 하나를 부여 |
| **프롬프트 수준 가드레일** | `CLAUDE.md`에 의존성, 범위, 작업 순서, 비밀 정보, 오류, 검사, 커밋에 관한 7가지 규칙을 포함 |
| **큰 작업 전 검토** | `[L]` 작업은 분할 후보이며 `[XL]` 작업은 분할과 사용자 확인이 필요 |

### 작업 크기

| 라벨 | 범위 | 일반적인 소요 시간 | 처리 |
|------|------|---------------------|------|
| `[S]` | 작은 변경 하나 | 30분 미만 | 바로 실행 |
| `[M]` | 완성된 기능 하나 | 30분～2시간 | 바로 실행 |
| `[L]` | 여러 파일 또는 로직 경로 | 2～4시간 | 유용하면 먼저 분할 |
| `[XL]` | 모듈을 가로지르는 작업 | 4시간 초과 | 먼저 분할하고 승인 요청 |

### 7가지 가드레일

`project-init-lite`는 생성된 `CLAUDE.md`에 다음 규칙을 넣습니다.

1. `SPEC.md`에 나열된 의존성만 추가하고 다른 의존성을 추가하기 전에 확인한다.
2. 사용자가 범위 업데이트를 승인할 때까지 MVP 경계를 변경하지 않는다.
3. `TODO.md`에 기록된 미완료 순서를 따른다.
4. 비밀 정보, API 키, 민감한 데이터를 소스 파일에 넣지 않는다.
5. 외부 호출에 오류 처리를 추가한다.
6. 변경 후 저장소에서 사용할 수 있는 lint와 테스트 명령을 실행한다.
7. 설정된 커밋 메시지 규칙을 사용한다.

잠금 라벨과 가드레일은 Markdown 규약입니다. 코딩 Agent가 지침을 읽고 따를 때 작동합니다. 이를 강제하는 런타임 훅이나 권한 시스템은 없습니다.

---

<a id="full-edition"></a>

## ⬆️ Full 에디션으로 이동

프로젝트에 다음 기능이 필요하면 [Full 에디션](../../../docs/lang/README_KO.md)으로 이동하세요.

- 전용 파일에 기록하는 아키텍처, 스키마, 인터페이스 결정
- 상태 전환과 모듈 ID를 사용하는 구조화된 Issue 추적
- 가역성 수준을 포함하는 결정 기록
- 세션 간 진행 상황 인수인계
- 큰 작업 및 Issue 모음을 위한 결정론적 트리아지 헤더
- 재사용 가능한 README 작성 Skill

기존 `SPEC.md`는 계속 유용합니다. Full Skills를 설치하고 SPEC을 검토한 뒤 `project-init`을 실행해 Full 워크플로가 선택한 추가 맥락을 생성하세요.

---

## 📂 프로젝트 구조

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

Lite 에디션은 저장소 루트의 [`LICENSE`](../../../LICENSE)를 공유합니다. 지침과 참고 자료만 포함합니다.

---

## 📌 참고 사항

- Skill 선택을 명확하게 유지하도록 하나의 코딩 환경에는 Full 또는 Lite 에디션 중 하나만 설치하세요.
- `project-init-lite`에는 기존의 완성된 `SPEC.md`가 필요합니다.
- Lite는 핵심 프로젝트 파일 3개를 유지합니다. 큰 SPEC에는 `docs/spec/` 아래에 모듈 문서를 추가할 수 있습니다.
- `scripts/sync-skills.sh lite`는 전역 Lite 설치 전에 관리 대상 Full Skills를 정리합니다.
- Skill 검색과 슬래시 명령 지원은 호스트마다 다릅니다.
- 저장소는 소스 Skill 폴더를 배포하며 패키지화된 `.skill` 릴리스를 제공하지 않습니다.
- 생성된 요구 사항, 제약, 작업을 실제 프로젝트에서 사용하기 전에 검토하세요.

Issue와 Pull Request는 [메인 저장소](https://github.com/bycht/ai-dev-context-framework)에서 받습니다.

---

<div align="center">

**사용할 만큼 작고 신뢰할 만큼 명시적인 맥락을 유지하세요.**

<br>

**MIT License** © [bycht](https://github.com/bycht)

</div>
