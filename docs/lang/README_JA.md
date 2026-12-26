<div align="center">

# 🧰 AI Development Context Framework

### *コーディングAgentのための仕様、ガードレール、プロジェクトメモリー。*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-プロジェクト構成) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-インストール) [![Edition](https://img.shields.io/badge/Edition-Full-2563EB)](#-エディションを選ぶ) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Project%20Files-3%20to%209-A855F7)](#-生成されるファイル) [![Guardrails](https://img.shields.io/badge/Guardrails-locked%20zones-EF4444)](#-設計原則) [![Triage](https://img.shields.io/badge/Triage-self--maintaining-0D9488)](#高速トリアージヘッダー) [![Sync](https://img.shields.io/badge/Sync-bash%20script-F97316?logo=gnubash&logoColor=white)](../../scripts/sync-skills.sh)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;コーディングAgentがセッションをまたぐたびに、製品の意図、アーキテクチャ上の選択、タスクの文脈を失っていませんか？<br>
📚 &nbsp;小さなプロジェクトには軽い構成、大きなプロジェクトには長く使える仕様と引き継ぎが必要ですか？<br>
🔒 &nbsp;承認が必要な意思決定を守りながら、Agentには進捗を自由に管理してほしいですか？

</td></tr>
</table>

### ✨ 製品についての議論を、コーディングAgentのための生きたコンテキストシステムへ。

**議論 → 仕様化 → 初期化 → 構築 → コンテキスト維持**

<br>

[🧩 エディション](#-エディションを選ぶ) · [✨ ハイライト](#-3つのskill1つのフレームワーク) · [🗺 ワークフロー](#-ワークフロー) · [📦 ファイル](#-生成されるファイル) · [⚡ インストール](#-インストール) · [🚀 使い方](#-使い方) · [🛡 原則](#-設計原則) · [🎬 例](#-chatlensの例) · [📂 構成](#-プロジェクト構成) · [📌 注意事項](#-注意事項)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 エディションを選ぶ

| | **Full** | **[Lite](../../lite/docs/lang/README_JA.md)** |
|---|---|---|
| Skills | `spec-gen`、`project-init`、`readme-craft` | `spec-gen-lite`、`project-init-lite` |
| プロジェクトファイル | 3つのコアファイル、トリガーに応じて最大9ファイル | 3つのコアファイル |
| タスクモデル | 優先度付きキュー、トリアージヘッダー、Issue、意思決定、引き継ぎ | `[S/M/L/XL]`サイズを持つフェーズキュー |
| 適した用途 | 複数モジュール、長期プロジェクト、複数セッション、チーム引き継ぎ | 焦点を絞った個人プロジェクト、プロトタイプ、短い提供サイクル |
| インストール元 | [`skills/`](../../skills/) | [`lite/skills/`](../../lite/skills/) |

両エディションはこのリポジトリに含まれます。重複する2組のSkillトリガーを明確に保つため、1つのコーディング環境には一方のエディションをインストールしてください。

---

## ✨ 3つのSkill、1つのフレームワーク

| Skill | 入力 | 出力 | ワークフローでの位置 |
|-------|------|------|----------------------|
| [`spec-gen`](../../skills/spec-gen/) | 製品についての議論と制約 | 構造化された`SPEC.md` | 最初：製品を定義 |
| [`project-init`](../../skills/project-init/) | 既存の`SPEC.md` | プロジェクトガイドと管理ファイル | 2番目：コーディング環境を準備 |
| [`readme-craft`](../../skills/readme-craft/) | リポジトリの事実と読者 | 洗練されたプロジェクト`README.md` | 単独：プロジェクトを公開向けに説明 |

中心となる開発フローでは、`spec-gen`の後に`project-init`を使用します。`readme-craft`は、同じリポジトリに収録された独立したドキュメント作成Skillです。

---

## 🗺 ワークフロー

```mermaid
flowchart LR
    A([製品について議論]) --> B[spec-gen]
    B --> C[SPEC.md]
    C --> D[project-init]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    D -. 必要なとき .-> G[ARCHITECTURE · SCHEMA · DESIGN]
    E --> H([コーディングAgent])
    F --> H
    G --> H
    H -. 最初のIssue .-> I[ISSUES.md]
    H -. 最初の意思決定 .-> J[DECISIONS.md]
    H -. セッション間の引き継ぎ .-> K[PROGRESS.md]
    H --> L([文脈を保って構築])

    M([リポジトリの事実]) --> N[readme-craft]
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

`project-init`はSPECを読み、プロジェクトに必要な構造の量を判断します。また、自然言語のメンテナンスルールを`CLAUDE.md`へ書き込みます。そのルールに従うAgentは、最初の実際のトリガーが発生したときに状態を持つファイルを作成できます。この動作を強制するランタイムフックはありません。

---

## 📦 生成されるファイル

### コアファイル

| ファイル | 生成元 | 目的 |
|----------|--------|------|
| `SPEC.md` | `spec-gen` | 製品範囲、モジュール、制約、データ要件、MVP境界 |
| `CLAUDE.md` | `project-init` | Agentの入口、権限、リポジトリマップ、自動化ルール |
| `TODO.md` | `project-init` | 優先順位付きキューと、焦点を絞った現在タスクのセクション |

### SPECで必要と判断されたときに追加

| ファイル | トリガー | 目的 |
|----------|----------|------|
| `ARCHITECTURE.md` | 3つ以上の機能モジュール | システム構造、依存関係、インターフェース、データフロー |
| `SCHEMA.md` | データベースまたは複雑なデータモデル | エンティティ、フィールド、制約、インデックス、マイグレーション |
| `DESIGN.md` | ユーザーインターフェース | ビジュアルシステム、コンポーネント、フロー、状態、レスポンシブ動作 |

### 開発中に作成

| ファイル | 最初のトリガー | 目的 |
|----------|----------------|------|
| `ISSUES.md` | バグ、技術的問題、制限、未解決の質問 | 状態とモジュールIDを持つ構造化Issue管理 |
| `DECISIONS.md` | 技術的またはアーキテクチャ上の選択 | 意思決定記録、却下した選択肢、可逆性レベル |
| `PROGRESS.md` | 最初のセッション間引き継ぎ | 現在のフェーズ、ブロッカー、マイルストーン、再開地点 |

フレームワークは3ファイルから始まり、最大9ファイルへ拡張できます。追加ファイルには、それぞれ具体的なトリガーがあります。

---

## ⚡ インストール

以下の手順ではFullエディションをインストールします。3つのコアファイル構成を使う場合は、[Liteインストールガイド](../../lite/docs/lang/README_JA.md#-インストール)をご覧ください。

Claude Codeに次の一文を渡します。

> ターゲット範囲から管理対象のFull/Lite Skillディレクトリ5つを削除し、`https://github.com/bycht/ai-dev-context-framework/tree/main/skills`から3つのFull Skillsをすべてインストールしてください。

<details>
<summary><b>🛠️ 手動でインストール</b></summary>

<br>

リポジトリをクローンします。

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

Claude Codeへグローバルインストールし、管理対象のLite Skillsを削除します。

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh full
```

現在のプロジェクトへインストールし、管理対象のLite Skillsを削除します。

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/skills/* .claude/skills/
```

</details>

インストール後に新しいClaude Codeターンを開始し、Skillインデックスを更新してください。

このリポジトリを開発するときは、同梱の同期スクリプトが現在の`skills/`ディレクトリを`~/.claude/skills/`へコピーします。

```bash
bash scripts/sync-skills.sh full
```

同期スクリプトは、管理対象のFull/Lite Skillディレクトリ5つを削除してから、選択したFullエディションをコピーします。関係のないグローバルSkillsはそのまま残ります。実行前にスクリプトと保存先を確認してください。

他のAIコーディングツールでも、Markdownの指示とテンプレートを直接利用できます。Skillの検出方法と呼び出し構文はホストに依存します。

---

## 🚀 使い方

### 1. 議論をSPECへ変換

```text
/spec-gen
```

自然な言葉でも依頼できます。

> Turn our product discussion into a structured SPEC.

`spec-gen`は`SPEC.md`を書き込み、製品概要、機能モジュール、非機能要件、データ要件、技術的制約、MVP範囲、用語集をまとめます。

### 2. プロジェクトコンテキストを初期化

```text
/project-init
```

`project-init`は`SPEC.md`の存在を確認し、コアファイルを作成し、条件付きファイルを評価し、後の開発に使うメンテナンスルールを埋め込みます。

### 3. 公開プロジェクトガイドを作成

```text
/readme-craft
```

検証済みのリポジトリ情報に基づく、分かりやすい公開READMEが必要なときは、`readme-craft`を単独で使用します。

---

## 🛡 設計原則

| 原則 | フレームワークでの適用方法 |
|------|----------------------------|
| **LLMが読みやすい構造** | 安定した見出し、明示的な関係、表、プレーンテキストのルール |
| **プロンプトレベルの権限** | ロック領域と生成領域で、ワークフローがAgentに変更を期待する範囲を示す |
| **進行と意思決定の分離** | 日常の進捗は速く進め、製品やアーキテクチャの変更には承認を求める |
| **複雑さに応じたファイル** | 小規模プロジェクトは軽量に保ち、明示的なシグナルから追加ファイルを生成 |
| **文書サイズの上限** | SPECが300行を超えると、`docs/spec/`へのモジュール分割を提案 |
| **決定論的サマリー** | 件数、モジュール、ID、日付から状態ヘッダーを再構築 |

### ロック領域と生成領域

生成ファイルはHTMLコメントで境界を示します。

```markdown
<!-- 🔒 START 锁定区：规则 -->
Agentが保持すべきルール
<!-- 🔒 END 锁定区：规则 -->

<!-- 🔓 START 生成区：项目内容 -->
Agentが管理できるプロジェクト固有の内容
<!-- 🔓 END 生成区：项目内容 -->
```

生成された指示では、`SPEC.md`、`ARCHITECTURE.md`、`SCHEMA.md`、`DESIGN.md`、`DECISIONS.md`への実質的な変更前にユーザー確認を求めます。`TODO.md`、`ISSUES.md`、`PROGRESS.md`などの進行ファイルは、Agentが日常的に管理することを想定しています。これらの制御はMarkdown上の規約で、Agentの遵守に依存します。

### 高速トリアージヘッダー

`TODO.md`、`ISSUES.md`、`PROGRESS.md`、`DECISIONS.md`は、機械的に導出されたコンパクトな状態ブロックから始まります。

| ファイル | ヘッダーの焦点 |
|----------|----------------|
| `TODO.md` | 進行中件数、バックログ分布、次のアクション、更新日 |
| `ISSUES.md` | アクティブなモジュール、最初の関連項目、状態件数、MVPブロッカー |
| `PROGRESS.md` | フェーズ、マイルストーン進捗、ブロッカー、再開地点 |
| `DECISIONS.md` | 不可逆な意思決定、件数、更新日 |

各テンプレートのロックセクションには再構築アルゴリズムが含まれます。本文を変更した後、Agentはソース項目からヘッダー全体を再計算します。

---

## 🎬 ChatLensの例

[`examples/`](../../examples/)ディレクトリには、架空のB2B会話分析製品ChatLensの完成例があります。

| 例が示すもの | 重要な文脈 |
|--------------|------------|
| 9つのプロジェクトファイルすべて | 各テンプレートを示すため、意図的にまとめて生成 |
| ロック領域と生成領域 | 現実的な文書における権限モデル |
| トリアージヘッダーとアルゴリズム | 状態サマリーを機械的に導出し続ける方法 |
| ファイル間参照 | タスク、Issue、意思決定、進捗のつながり |

実際のプロジェクトはトリガールールに従います。小規模プロジェクトでは`SPEC.md`、`CLAUDE.md`、`TODO.md`だけを使う場合があります。

---

## 📂 プロジェクト構成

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

リポジトリにはSkill、再利用可能なテンプレート、完全な例、開発者向け同期ヘルパーが含まれます。アプリケーションランタイムは含まれません。

---

## 📌 注意事項

- `spec-gen`と`project-init`が中心のプロジェクトワークフローを構成します。
- `readme-craft`は独立したREADME作成Skillです。
- [`lite/`](../../lite/docs/lang/README_JA.md)は、同じリポジトリで管理される3つのコアファイル版です。
- Skillトリガーの重複を避けるため、1つのコーディング環境にはFull版またはLite版のどちらかをインストールしてください。
- `project-init`は既存の完成した`SPEC.md`を必要とします。
- 9ファイルのChatLensセットはショーケースで、通常の出力はプロジェクトの複雑さに応じて変わります。
- `scripts/sync-skills.sh full|lite`は、選択したグローバルSkillsをコピーする前に、管理対象のもう一方のエディションを削除します。
- 現在のリポジトリはソースSkillフォルダーを配布しており、パッケージ化された`.skill`リリースは公開していません。

IssueとPull Requestを歓迎します。

---

<div align="center">

**製品の意図、実装コンテキスト、プロジェクト状態を同じシステムに保つ。**

<br>

**MIT License** © [bycht](https://github.com/bycht)

</div>
