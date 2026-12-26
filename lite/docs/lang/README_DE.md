<div align="center">

# 🪶 AI Development Context Framework Lite

### *Drei Kerndateien für fokussierte KI-gestützte Entwicklung.*

[![Lizenz: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-projektstruktur) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-installation) [![Edition](https://img.shields.io/badge/Edition-Lite-2563EB)](#-lite-wählen) [![Sterne](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Kerndateien](https://img.shields.io/badge/Core%20Files-3-A855F7)](#-drei-kernprojektdateien) [![Skills](https://img.shields.io/badge/Skills-2-0D9488)](#-zwei-skills) [![Leitplanken](https://img.shields.io/badge/Guardrails-7-EF4444)](#-gestaltungsprinzipien) [![Aufgabengrößen](https://img.shields.io/badge/Task%20sizing-S%20to%20XL-F97316)](#aufgabengrößen)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;Dein Coding-Agent verliert die Produktgrenze, sobald eine neue Sitzung beginnt?<br>
🪶 &nbsp;Ein Kontextsystem mit neun Dateien wirkt für ein fokussiertes Einzelprojekt zu umfangreich?<br>
📏 &nbsp;Aufgaben sehen klein aus, bis sie sich über mehrere Dateien und Arbeitsstunden ausdehnen?

</td></tr>
</table>

### ✨ Verwandle Produktgespräche in ein Betriebshandbuch aus drei Dateien.

**Besprechen → spezifizieren → initialisieren → jeweils eine dimensionierte Aufgabe entwickeln**

<br>

[🧩 Edition](#-lite-wählen) · [✨ Skills](#-zwei-skills) · [🗺 Ablauf](#-arbeitsablauf) · [📦 Dateien](#-drei-kernprojektdateien) · [⚡ Installation](#-installation) · [🚀 Verwendung](#-verwendung) · [🛡 Prinzipien](#-gestaltungsprinzipien) · [⬆️ Full](#full-edition) · [📂 Struktur](#-projektstruktur) · [📌 Hinweise](#-hinweise)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 Lite wählen

Lite ist die kompakte Edition des [AI Development Context Framework](../../../docs/lang/README_DE.md). Sie behält eine Anforderungsdatei, einen Agentenleitfaden und eine Aufgabenwarteschlange.

| | **Lite** | **[Full](../../../docs/lang/README_DE.md#-edition-wählen)** |
|---|---|---|
| Skills | `spec-gen-lite`, `project-init-lite` | `spec-gen`, `project-init`, `readme-craft` |
| Projektdateien | 3 Kerndateien | 3 Kerndateien, bei Auslösung bis zu 9 |
| Aufgabenmodell | Phasenwarteschlange mit Größen `[S/M/L/XL]` | Prioritätswarteschlange mit deterministischen Triage-Kopfzeilen |
| Am besten geeignet für | Fokussierte Einzelprojekte, Prototypen und kurze Lieferzyklen | Arbeit mit mehreren Modulen, lange Projekte, mehrere Sitzungen oder Teamübergaben |

Installiere eine Edition in einer Coding-Umgebung, damit sich überschneidende Skill-Auslöser eindeutig bleiben.

---

## ✨ Zwei Skills

| Skill | Eingabe | Ausgabe | Platz im Arbeitsablauf |
|-------|---------|---------|------------------------|
| [`spec-gen-lite`](../../skills/spec-gen-lite/) | Produktgespräch und Einschränkungen | Eine strukturierte `SPEC.md` | Zuerst: Produkt definieren |
| [`project-init-lite`](../../skills/project-init-lite/) | Eine vorhandene `SPEC.md` | `CLAUDE.md` und `TODO.md` | Danach: Coding-Umgebung vorbereiten |

Der Lite-Ablauf besitzt keine Anwendungslaufzeit, keinen Hintergrunddienst und keine externe Abhängigkeit. Sein Verhalten entsteht aus Markdown-Anweisungen, die der Coding-Agent liest und befolgt.

---

## 🗺 Arbeitsablauf

```mermaid
flowchart LR
    A([Produkt besprechen]) --> B[spec-gen-lite]
    B --> C[SPEC.md]
    C --> D[project-init-lite]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    E --> G([Coding-Agent])
    F --> G
    G --> H[Eine Aufgabe]
    H --> I[Selbsttest]
    I --> J[Einschränkungen prüfen]
    J --> K[Commit]
    K -. nächste Aufgabe .-> G
    K --> L([Fokussierte Auslieferung])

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

[`WORKFLOW.md`](../../WORKFLOW.md) enthält direkt nutzbare Prompts für Anforderungen, die Ausführung einzelner Aufgaben, Validierung und Phasenprüfung.

---

## 📦 Drei Kernprojektdateien

| Datei | Quelle | Zweck |
|-------|--------|-------|
| `SPEC.md` | `spec-gen-lite` | Produktübersicht, Benutzer, Module, Einschränkungen, Datenbedarf und MVP-Grenze |
| `CLAUDE.md` | `project-init-lite` | Agentenverhalten, feste Einschränkungen, Entwicklungszyklus, Codekonventionen und Sitzungskontext |
| `TODO.md` | `project-init-lite` | Phasenbasierte Warteschlange mit Aufwandskennzeichnungen und einem Protokoll abgeschlossener Aufgaben |

Lite erzeugt stets dieselben drei Kerndateien. Eine SPEC mit mehr als 300 Zeilen fordert zusätzliche Moduldokumente unter `docs/spec/` an, während `SPEC.md` der Navigationseinstieg bleibt.

---

## ⚡ Installation

Gib Claude Code diese Zeile:

> Entferne die fünf verwalteten Skill-Verzeichnisse der Full- und Lite-Edition aus dem Zielbereich und installiere anschließend beide Lite-Skills aus `https://github.com/bycht/ai-dev-context-framework/tree/main/lite/skills`.

<details>
<summary><b>🛠️ Manuell installieren</b></summary>

<br>

Klone das Repository:

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

Installiere Lite global für Claude Code und bereinige alle verwalteten Full-Skills:

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh lite
```

Installiere Lite im aktuellen Projekt und bereinige alle verwalteten Full-Skills:

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/lite/skills/* .claude/skills/
```

</details>

Starte nach der Installation einen neuen Claude-Code-Turn, damit der Skill-Index aktualisiert wird. Andere KI-Coding-Werkzeuge können die beiden `SKILL.md`-Dateien direkt verwenden; Erkennung und Aufrufsyntax hängen vom Host ab.

---

## 🚀 Verwendung

### 1. Produktspezifikation erzeugen

```text
/spec-gen-lite
```

Oder frage in natürlicher Sprache:

> Verwandle unser Produktgespräch in eine Lite-SPEC.

Der Skill prüft Projektname, Zielbenutzer, Kernmodule, Technologieentscheidungen und MVP-Grenze, bevor er `SPEC.md` schreibt.

### 2. Kontext aus drei Dateien initialisieren

```text
/project-init-lite
```

Der Skill liest `SPEC.md`, schreibt `CLAUDE.md` und erstellt eine phasenbasierte `TODO.md` mit einer Aufwandskennzeichnung für jeden Eintrag.

### 3. Eine Aufgabe durch den Ablauf führen

```text
Beginne mit dem ausgewählten TODO-Eintrag. Bearbeite ausschließlich diesen Eintrag, aktualisiere TODO.md, führe die verfügbaren Prüfungen aus, vergleiche das Ergebnis mit CLAUDE.md und nenne die geänderten Dateien.
```

Fahre mit dem nächsten Eintrag fort, nachdem die aktuelle Aufgabe geprüft wurde.

---

## 🛡 Gestaltungsprinzipien

| Prinzip | Verhalten von Lite |
|---------|--------------------|
| **Festes Kontextbudget** | Das Projekt bleibt bei drei primären Dateien |
| **Ausdrückliche MVP-Grenze** | `SPEC.md` hält enthaltenen und zurückgestellten Umfang fest |
| **Fokus auf eine Aufgabe** | Der Entwicklungszyklus bearbeitet jeweils einen ausgewählten TODO-Eintrag |
| **Sichtbarer Aufwand** | Jede Aufgabe erhält eine Kennzeichnung `[S]`, `[M]`, `[L]` oder `[XL]` |
| **Leitplanken auf Prompt-Ebene** | `CLAUDE.md` enthält sieben Regeln für Abhängigkeiten, Umfang, Aufgabenreihenfolge, Geheimnisse, Fehler, Prüfungen und Commits |
| **Prüfung vor großen Arbeiten** | `[L]`-Arbeit kann aufgeteilt werden; `[XL]`-Arbeit erfordert eine Aufteilung und Bestätigung durch den Benutzer |

### Aufgabengrößen

| Kennzeichnung | Umfang | Typische Dauer | Handhabung |
|---------------|--------|----------------|------------|
| `[S]` | Eine kleine Änderung | Unter 30 Minuten | Direkt ausführen |
| `[M]` | Eine vollständige Funktion | 30 Minuten bis 2 Stunden | Direkt ausführen |
| `[L]` | Mehrere Dateien oder Logikpfade | 2 bis 4 Stunden | Bei Bedarf zuerst aufteilen |
| `[XL]` | Modulübergreifende Arbeit | Über 4 Stunden | Zuerst aufteilen und Freigabe einholen |

### Sieben Leitplanken

`project-init-lite` schreibt diese Regeln in die erzeugte `CLAUDE.md`:

1. Füge nur in `SPEC.md` aufgeführte Abhängigkeiten hinzu; frage vor jeder weiteren Abhängigkeit nach.
2. Ändere die MVP-Grenze erst, nachdem der Benutzer einer Umfangsänderung zugestimmt hat.
3. Befolge die in `TODO.md` dokumentierte Reihenfolge unerledigter Aufgaben.
4. Halte Geheimnisse, API-Schlüssel und sensible Daten aus Quelldateien fern.
5. Ergänze Fehlerbehandlung rund um externe Aufrufe.
6. Führe nach einer Änderung die verfügbaren Lint- und Testbefehle des Repositorys aus.
7. Verwende chinesische Commit-Nachrichten im Format `type(scope): description`.

Die gesperrten Kennzeichnungen und Leitplanken sind Markdown-Konventionen. Sie hängen davon ab, dass der Coding-Agent die Anweisungen liest und befolgt; kein Laufzeit-Hook oder Berechtigungssystem erzwingt sie.

---

<a id="full-edition"></a>

## ⬆️ Zur Full-Edition wechseln

Wechsle zur [Full-Edition](../../../docs/lang/README_DE.md#-edition-wählen), wenn das Projekt eine dieser Fähigkeiten benötigt:

- Architektur-, Schema- oder Schnittstellenentscheidungen in eigenen Dateien
- Strukturierte Problemverfolgung mit Statusübergängen und Modul-IDs
- Entscheidungsprotokolle mit Umkehrbarkeitsstufen
- Sitzungsübergreifende Fortschrittsübergaben
- Deterministische Triage-Kopfzeilen für größere Aufgaben- und Problemmengen
- Einen wiederverwendbaren Skill zum Schreiben von READMEs

Die vorhandene `SPEC.md` bleibt nützlich. Installiere die Full-Skills, prüfe die SPEC und führe `project-init` aus, um den zusätzlichen, vom Full-Ablauf ausgewählten Kontext zu erzeugen.

---

## 📂 Projektstruktur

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

Die Lite-Edition verwendet die [`LICENSE`](../../../LICENSE) im Stammverzeichnis des Repositorys. Sie enthält ausschließlich Anweisungen und Referenzmaterial.

---

## 📌 Hinweise

- Installiere in einer Coding-Umgebung entweder die Full- oder die Lite-Edition, damit die Skill-Auswahl eindeutig bleibt.
- `project-init-lite` erwartet eine vorhandene, vollständige `SPEC.md`.
- Lite behält drei Kernprojektdateien; eine große SPEC kann zusätzliche Moduldokumente unter `docs/spec/` erhalten.
- `scripts/sync-skills.sh lite` bereinigt die verwalteten Full-Skills vor einer globalen Lite-Installation.
- Die Unterstützung für Skill-Erkennung und Slash-Befehle variiert je nach Host.
- Das Repository verteilt Skill-Quellordner und veröffentlicht keine gepackten `.skill`-Releases.
- Prüfe erzeugte Anforderungen, Einschränkungen und Aufgaben, bevor du sie in einem realen Projekt verwendest.

Issues und Pull Requests gehören in das [Haupt-Repository](https://github.com/bycht/ai-dev-context-framework).

---

<div align="center">

**Halte den Kontext klein genug für die Praxis und ausdrücklich genug für Vertrauen.**

<br>

**MIT-Lizenz** © [bycht](https://github.com/bycht)

</div>
