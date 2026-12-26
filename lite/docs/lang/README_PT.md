<div align="center">

# 🪶 AI Development Context Framework Lite

### *Três arquivos principais para um desenvolvimento assistido por IA com foco.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-estrutura-do-projeto) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-instalação) [![Edition](https://img.shields.io/badge/Edition-Lite-2563EB)](#-escolha-lite) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Core%20Files-3-A855F7)](#-três-arquivos-principais-do-projeto) [![Skills](https://img.shields.io/badge/Skills-2-0D9488)](#-dois-skills) [![Guardrails](https://img.shields.io/badge/Guardrails-7-EF4444)](#-princípios-de-design) [![Task sizing](https://img.shields.io/badge/Task%20sizing-S%20to%20XL-F97316)](#dimensionamento-de-tarefas)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;Seu Agent de programação perde os limites do produto quando uma nova sessão começa?<br>
🪶 &nbsp;Um sistema de contexto com nove arquivos parece pesado para um projeto individual e focado?<br>
📏 &nbsp;As tarefas parecem pequenas até se expandirem por vários arquivos e horas de trabalho?

</td></tr>
</table>

### ✨ Transforme uma conversa de produto em um manual operacional de três arquivos principais.

**Conversar → especificar → inicializar → construir uma tarefa dimensionada por vez**

<br>

[🧩 Edição](#-escolha-lite) · [✨ Skills](#-dois-skills) · [🗺 Fluxo](#-fluxo-de-trabalho) · [📦 Arquivos](#-três-arquivos-principais-do-projeto) · [⚡ Instalação](#-instalação) · [🚀 Uso](#-uso) · [🛡 Princípios](#-princípios-de-design) · [⬆️ Full](#full-edition) · [📂 Estrutura](#-estrutura-do-projeto) · [📌 Notas](#-notas)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 Escolha Lite

Lite é a edição compacta do [AI Development Context Framework](../../../docs/lang/README_PT.md). Ela mantém um arquivo de requisitos, um guia do Agent e uma fila de tarefas.

| | **Lite** | **[Full](../../../docs/lang/README_PT.md#-escolha-uma-edição)** |
|---|---|---|
| Skills | `spec-gen-lite`, `project-init-lite` | `spec-gen`, `project-init`, `readme-craft` |
| Arquivos do projeto | 3 arquivos principais | 3 arquivos principais, até 9 quando acionados |
| Modelo de tarefas | Fila por fases com dimensionamento `[S/M/L/XL]` | Fila priorizada com cabeçalhos de triagem determinísticos |
| Melhor opção | Projetos individuais focados, protótipos e ciclos curtos de entrega | Trabalho com vários módulos, projetos longos, várias sessões ou transições em equipe |

Instale apenas uma edição em cada ambiente de programação para manter claros os gatilhos de Skill que se sobrepõem.

---

## ✨ Dois Skills

| Skill | Entrada | Saída | Lugar no fluxo |
|-------|---------|-------|----------------|
| [`spec-gen-lite`](../../skills/spec-gen-lite/) | Conversa de produto e restrições | Um `SPEC.md` estruturado | Primeiro: definir o produto |
| [`project-init-lite`](../../skills/project-init-lite/) | Um `SPEC.md` existente | `CLAUDE.md` e `TODO.md` | Segundo: preparar o ambiente de programação |

O fluxo Lite não possui runtime de aplicativo, serviço em segundo plano ou dependência externa. Seu comportamento vem de instruções Markdown lidas e seguidas pelo Agent de programação.

---

## 🗺 Fluxo de trabalho

```mermaid
flowchart LR
    A([Conversar sobre o produto]) --> B[spec-gen-lite]
    B --> C[SPEC.md]
    C --> D[project-init-lite]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    E --> G([Agent de programação])
    F --> G
    G --> H[Uma tarefa]
    H --> I[Autoteste]
    I --> J[Verificação de restrições]
    J --> K[Commit]
    K -. próxima tarefa .-> G
    K --> L([Entrega com foco])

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

[`WORKFLOW.md`](../../WORKFLOW.md) oferece prompts prontos para copiar para requisitos, execução de uma tarefa, validação e revisão de fases.

---

## 📦 Três arquivos principais do projeto

| Arquivo | Origem | Finalidade |
|---------|--------|------------|
| `SPEC.md` | `spec-gen-lite` | Visão geral do produto, usuários, módulos, restrições, necessidades de dados e limites do MVP |
| `CLAUDE.md` | `project-init-lite` | Comportamento do Agent, restrições rígidas, ciclo de desenvolvimento, convenções de código e contexto da sessão |
| `TODO.md` | `project-init-lite` | Fila por fases com rótulos de esforço e um registro de tarefas concluídas |

Lite sempre gera os mesmos três arquivos principais. Um SPEC com mais de 300 linhas solicita documentos de módulo adicionais em `docs/spec/`, enquanto `SPEC.md` permanece como ponto de entrada da navegação.

---

## ⚡ Instalação

Passe esta instrução ao Claude Code:

> Remova os cinco diretórios gerenciados de Skills Full e Lite do escopo de destino e depois instale os dois Skills Lite a partir de `https://github.com/bycht/ai-dev-context-framework/tree/main/lite/skills`.

<details>
<summary><b>🛠️ Instalação manual</b></summary>

<br>

Clone o repositório:

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

Instale Lite globalmente para o Claude Code e limpe os Skills Full gerenciados:

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh lite
```

Instale Lite no projeto atual e limpe os Skills Full gerenciados:

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/lite/skills/* .claude/skills/
```

</details>

Inicie um novo turno do Claude Code após a instalação para atualizar o índice de Skills. Outras ferramentas de programação com IA podem usar diretamente os dois arquivos `SKILL.md`; a descoberta e a sintaxe de invocação dependem do host.

---

## 🚀 Uso

### 1. Gere a especificação do produto

```text
/spec-gen-lite
```

Ou peça com linguagem natural:

> Transforme nossa conversa de produto em um SPEC Lite.

O Skill verifica o nome do projeto, os usuários-alvo, os módulos principais, as escolhas de tecnologia e os limites do MVP antes de gravar `SPEC.md`.

### 2. Inicialize o contexto de três arquivos principais

```text
/project-init-lite
```

O Skill lê `SPEC.md`, grava `CLAUDE.md` e cria um `TODO.md` por fases com um rótulo de esforço em cada item.

### 3. Execute uma tarefa pelo ciclo

```text
Inicie o item selecionado de TODO. Trabalhe apenas neste item, atualize TODO.md, execute as verificações disponíveis, compare o resultado com CLAUDE.md e relate os arquivos alterados.
```

Continue com o próximo item depois que a tarefa atual for verificada.

---

## 🛡 Princípios de design

| Princípio | Comportamento da Lite |
|-----------|-----------------------|
| **Orçamento de contexto fixo** | O projeto permanece com três arquivos principais |
| **Limites explícitos do MVP** | `SPEC.md` registra o escopo incluído e adiado |
| **Foco em uma tarefa** | O ciclo de desenvolvimento processa um item selecionado de TODO por vez |
| **Esforço visível** | Cada tarefa recebe um rótulo `[S]`, `[M]`, `[L]` ou `[XL]` |
| **Guardrails no nível das instruções** | `CLAUDE.md` contém sete regras para dependências, escopo, ordem de tarefas, segredos, erros, verificações e commits |
| **Revisão antes de trabalho grande** | Trabalho `[L]` é candidato a divisão; trabalho `[XL]` exige divisão e confirmação do usuário |

### Dimensionamento de tarefas

| Rótulo | Escopo | Duração típica | Tratamento |
|--------|--------|----------------|------------|
| `[S]` | Uma pequena alteração | Menos de 30 minutos | Executar diretamente |
| `[M]` | Uma funcionalidade completa | De 30 minutos a 2 horas | Executar diretamente |
| `[L]` | Vários arquivos ou caminhos lógicos | De 2 a 4 horas | Dividir primeiro quando for útil |
| `[XL]` | Trabalho entre módulos | Mais de 4 horas | Dividir primeiro e pedir aprovação |

### Sete guardrails

`project-init-lite` coloca estas regras no `CLAUDE.md` gerado:

1. Adicionar apenas dependências listadas em `SPEC.md`; perguntar antes de adicionar outra.
2. Manter os limites do MVP inalterados até que o usuário aprove uma atualização de escopo.
3. Seguir a ordem das tarefas não concluídas registrada em `TODO.md`.
4. Manter segredos, chaves de API e dados sensíveis fora dos arquivos de origem.
5. Adicionar tratamento de erros em chamadas externas.
6. Executar os comandos disponíveis de lint e teste do repositório após uma alteração.
7. Usar mensagens de commit em chinês no formato `type(scope): description`.

Os rótulos bloqueados e os guardrails são convenções de Markdown. Eles dependem de o Agent de programação ler e seguir as instruções; nenhum hook de execução ou sistema de permissões os impõe.

---

<a id="full-edition"></a>

## ⬆️ Passe para a edição Full

Passe para a [edição Full](../../../docs/lang/README_PT.md) quando o projeto precisar de qualquer uma destas capacidades:

- Decisões de arquitetura, esquema ou interface em arquivos dedicados
- Acompanhamento estruturado de problemas com transições de estado e IDs de módulo
- Registros de decisões com níveis de reversibilidade
- Transições de progresso entre sessões
- Cabeçalhos de triagem determinísticos para conjuntos maiores de tarefas e problemas
- Um Skill reutilizável para escrever README

O `SPEC.md` existente continua útil. Instale os Skills da edição Full, revise o SPEC e execute `project-init` para gerar o contexto adicional selecionado pelo fluxo Full.

---

## 📂 Estrutura do projeto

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

A edição Lite compartilha o arquivo [`LICENSE`](../../../LICENSE) na raiz do repositório. Ela contém apenas instruções e material de referência.

---

## 📌 Notas

- Instale a edição Full ou Lite em cada ambiente de programação para manter clara a seleção de Skills.
- `project-init-lite` espera um `SPEC.md` existente e completo.
- Lite mantém três arquivos principais do projeto; um SPEC grande pode adicionar documentos de módulo em `docs/spec/`.
- `scripts/sync-skills.sh lite` limpa os Skills Full gerenciados antes de uma instalação global da Lite.
- O suporte do host à descoberta de Skills e aos comandos slash varia.
- O repositório distribui pastas de origem dos Skills e não publica versões `.skill` empacotadas.
- Revise os requisitos, as restrições e as tarefas geradas antes de usá-los em um projeto real.

Issues e pull requests pertencem ao [repositório principal](https://github.com/bycht/ai-dev-context-framework).

---

<div align="center">

**Mantenha o contexto pequeno o bastante para usar e explícito o bastante para confiar.**

<br>

**Licença MIT** © [bycht](https://github.com/bycht)

</div>
