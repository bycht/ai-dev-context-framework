<div align="center">

# 🪶 AI Development Context Framework Lite

### *集中したAI支援開発のための3つのコアファイル。*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-プロジェクト構成) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-インストール) [![Edition](https://img.shields.io/badge/Edition-Lite-2563EB)](#-liteを選ぶ) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Core%20Files-3-A855F7)](#-3つのコアプロジェクトファイル) [![Skills](https://img.shields.io/badge/Skills-2-0D9488)](#-2つのskill) [![Guardrails](https://img.shields.io/badge/Guardrails-7-EF4444)](#-設計原則) [![Task sizing](https://img.shields.io/badge/Task%20sizing-S%20to%20XL-F97316)](#タスクサイズ)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;新しいセッションが始まるたびに、コーディングAgentが製品の境界を見失っていませんか？<br>
🪶 &nbsp;焦点を絞った個人プロジェクトに、9ファイルのコンテキストシステムは重く感じますか？<br>
📏 &nbsp;小さく見えたタスクが、複数ファイルと何時間もの作業へ広がっていませんか？

</td></tr>
</table>

### ✨ 製品についての議論を、3ファイルの運用マニュアルへ。

**議論 → 仕様化 → 初期化 → サイズを付けたタスクを1つずつ構築**

<br>

[🧩 エディション](#-liteを選ぶ) · [✨ Skills](#-2つのskill) · [🗺 ワークフロー](#-ワークフロー) · [📦 ファイル](#-3つのコアプロジェクトファイル) · [⚡ インストール](#-インストール) · [🚀 使い方](#-使い方) · [🛡 原則](#-設計原則) · [⬆️ Full](#full-edition) · [📂 構成](#-プロジェクト構成) · [📌 注意事項](#-注意事項)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 Liteを選ぶ

Liteは[AI Development Context Framework](../../../docs/lang/README_JA.md)のコンパクト版です。要件ファイル1つ、Agentガイド1つ、タスクキュー1つを維持します。

| | **Lite** | **[Full](../../../docs/lang/README_JA.md#-エディションを選ぶ)** |
|---|---|---|
| Skills | `spec-gen-lite`、`project-init-lite` | `spec-gen`、`project-init`、`readme-craft` |
| プロジェクトファイル | 3つのコアファイル | 3つのコアファイル、トリガーに応じて最大9ファイル |
| タスクモデル | `[S/M/L/XL]`サイズを持つフェーズキュー | 決定論的トリアージヘッダーを持つ優先度付きキュー |
| 適した用途 | 焦点を絞った個人プロジェクト、プロトタイプ、短い提供サイクル | 複数モジュール、長期プロジェクト、複数セッション、チーム引き継ぎ |

重複するSkillトリガーを明確に保つため、1つのコーディング環境には一方のエディションをインストールしてください。

---

## ✨ 2つのSkill

| Skill | 入力 | 出力 | ワークフローでの位置 |
|-------|------|------|----------------------|
| [`spec-gen-lite`](../../skills/spec-gen-lite/) | 製品についての議論と制約 | 構造化された`SPEC.md` | 最初：製品を定義 |
| [`project-init-lite`](../../skills/project-init-lite/) | 既存の`SPEC.md` | `CLAUDE.md`と`TODO.md` | 2番目：コーディング環境を準備 |

Liteワークフローには、アプリケーションランタイム、バックグラウンドサービス、外部依存関係はありません。動作は、コーディングAgentが読み取って従うMarkdownの指示から生まれます。

---

## 🗺 ワークフロー

```mermaid
flowchart LR
    A([製品について議論]) --> B[spec-gen-lite]
    B --> C[SPEC.md]
    C --> D[project-init-lite]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    E --> G([コーディングAgent])
    F --> G
    G --> H[1つのタスク]
    H --> I[セルフテスト]
    I --> J[制約チェック]
    J --> K[コミット]
    K -. 次のタスク .-> G
    K --> L([焦点を絞った提供])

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

[`WORKFLOW.md`](../../WORKFLOW.md)には、要件整理、単一タスク実行、検証、フェーズレビューにそのまま使えるプロンプトがあります。

---

## 📦 3つのコアプロジェクトファイル

| ファイル | 生成元 | 目的 |
|----------|--------|------|
| `SPEC.md` | `spec-gen-lite` | 製品概要、ユーザー、モジュール、制約、データ要件、MVP境界 |
| `CLAUDE.md` | `project-init-lite` | Agentの動作、厳格な制約、開発ループ、コード規約、セッションコンテキスト |
| `TODO.md` | `project-init-lite` | 工数ラベルと完了タスクログを持つフェーズベースのキュー |

Liteは常に同じ3つのコアファイルを生成します。SPECが300行を超えると`docs/spec/`配下に追加のモジュール文書を作るよう提案し、`SPEC.md`はナビゲーションの入口として残ります。

---

## ⚡ インストール

Claude Codeに次の一文を渡します。

> ターゲット範囲から管理対象のFull/Lite Skillディレクトリ5つを削除し、`https://github.com/bycht/ai-dev-context-framework/tree/main/lite/skills`から両方のLite Skillsをインストールしてください。

<details>
<summary><b>🛠️ 手動でインストール</b></summary>

<br>

リポジトリをクローンします。

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

Claude CodeへLiteをグローバルインストールし、管理対象のFull Skillsを削除します。

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh lite
```

現在のプロジェクトへLiteをインストールし、管理対象のFull Skillsを削除します。

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/lite/skills/* .claude/skills/
```

</details>

インストール後に新しいClaude Codeターンを開始し、Skillインデックスを更新してください。他のAIコーディングツールでは2つの`SKILL.md`を直接利用できます。検出方法と呼び出し構文はホストに依存します。

---

## 🚀 使い方

### 1. 製品仕様を生成

```text
/spec-gen-lite
```

自然な言葉でも依頼できます。

> Turn our product discussion into a Lite SPEC.

Skillは`SPEC.md`を書き込む前に、プロジェクト名、対象ユーザー、コアモジュール、技術選択、MVP境界を確認します。

### 2. 3ファイルのコンテキストを初期化

```text
/project-init-lite
```

Skillは`SPEC.md`を読み、`CLAUDE.md`を書き込み、各項目に工数ラベルを付けたフェーズ別`TODO.md`を作成します。

### 3. 1つのタスクをループで実行

```text
Start the selected TODO item. Work on this item only, update TODO.md, run the available checks, compare the result with CLAUDE.md, and report the changed files.
```

現在のタスクを確認した後、次の項目へ進みます。

---

## 🛡 設計原則

| 原則 | Liteの動作 |
|------|------------|
| **固定コンテキスト予算** | プロジェクトを主要3ファイルに保つ |
| **明示的なMVP境界** | `SPEC.md`に対象範囲と保留範囲を記録 |
| **1タスクへの集中** | 開発ループは選択したTODO項目を一度に1つ扱う |
| **工数の可視化** | 各タスクに`[S]`、`[M]`、`[L]`、`[XL]`のいずれかを付与 |
| **プロンプトレベルのガードレール** | `CLAUDE.md`に依存関係、範囲、タスク順序、シークレット、エラー、チェック、コミットに関する7つのルールを収録 |
| **大きな作業の事前レビュー** | `[L]`は分割候補。`[XL]`は分割とユーザー確認が必要 |

### タスクサイズ

| ラベル | 範囲 | 標準所要時間 | 対応 |
|--------|------|--------------|------|
| `[S]` | 小さな変更1つ | 30分未満 | 直接実行 |
| `[M]` | 完成した機能1つ | 30分～2時間 | 直接実行 |
| `[L]` | 複数ファイルまたはロジック経路 | 2～4時間 | 有用な場合は先に分割 |
| `[XL]` | モジュール横断の作業 | 4時間超 | 先に分割し承認を求める |

### 7つのガードレール

`project-init-lite`は生成する`CLAUDE.md`に次のルールを配置します。

1. `SPEC.md`に記載された依存関係だけを追加し、別の依存関係を加える前に確認する。
2. ユーザーが範囲の更新を承認するまで、MVP境界を変更しない。
3. `TODO.md`に記録された未完了の順序に従う。
4. シークレット、APIキー、機密データをソースファイルへ含めない。
5. 外部呼び出しにエラー処理を追加する。
6. 変更後にリポジトリで利用できるlintとテストコマンドを実行する。
7. 設定済みのコミットメッセージ規約を使用する。

ロック済みラベルとガードレールはMarkdown上の規約です。コーディングAgentが指示を読み、従うことで機能します。これらを強制するランタイムフックや権限システムはありません。

---

<a id="full-edition"></a>

## ⬆️ Fullエディションへ移行

プロジェクトに次の機能が必要になったら、[Fullエディション](../../../docs/lang/README_JA.md)へ移行します。

- 専用ファイルに記録するアーキテクチャ、スキーマ、インターフェースの意思決定
- 状態遷移とモジュールIDを持つ構造化Issue管理
- 可逆性レベルを持つ意思決定記録
- セッション間の進捗引き継ぎ
- 大規模なタスク・Issue集合向けの決定論的トリアージヘッダー
- 再利用可能なREADME作成Skill

既存の`SPEC.md`はそのまま役立ちます。Full版のSkillsをインストールし、SPECを確認してから`project-init`を実行し、Fullワークフローが選択する追加コンテキストを生成してください。

---

## 📂 プロジェクト構成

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

Liteエディションはリポジトリルートの[`LICENSE`](../../../LICENSE)を共有します。含まれるのは指示と参考資料だけです。

---

## 📌 注意事項

- Skill選択を明確に保つため、1つのコーディング環境にはFull版またはLite版のどちらかをインストールしてください。
- `project-init-lite`は既存の完成した`SPEC.md`を必要とします。
- Liteは3つのコアプロジェクトファイルを維持します。大きなSPECでは`docs/spec/`配下にモジュール文書を追加できます。
- `scripts/sync-skills.sh lite`は、グローバルLiteインストールの前に管理対象のFull Skillsを削除します。
- Skillの検出とスラッシュコマンドへの対応はホストによって異なります。
- リポジトリはソースSkillフォルダーを配布し、パッケージ化された`.skill`リリースは公開していません。
- 生成された要件、制約、タスクは、実際のプロジェクトで使う前に確認してください。

IssueとPull Requestは[メインリポジトリ](https://github.com/bycht/ai-dev-context-framework)で受け付けています。

---

<div align="center">

**使えるほど小さく、信頼できるほど明示的なコンテキストを保つ。**

<br>

**MIT License** © [bycht](https://github.com/bycht)

</div>
