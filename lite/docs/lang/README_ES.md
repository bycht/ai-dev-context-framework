<div align="center">

# 🪶 AI Development Context Framework Lite

### *Tres archivos principales para un desarrollo asistido por IA con foco.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../../LICENSE) [![Markdown](https://img.shields.io/badge/Made%20with-Markdown-0EA5E9?logo=markdown&logoColor=white)](#-estructura-del-proyecto) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-7C3AED?logo=anthropic&logoColor=white)](#-instalación) [![Edition](https://img.shields.io/badge/Edition-Lite-2563EB)](#-elige-lite) [![Stars](https://img.shields.io/github/stars/bycht/ai-dev-context-framework?style=social)](https://github.com/bycht/ai-dev-context-framework)

[![Files](https://img.shields.io/badge/Core%20Files-3-A855F7)](#-tres-archivos-principales-del-proyecto) [![Skills](https://img.shields.io/badge/Skills-2-0D9488)](#-dos-skills) [![Guardrails](https://img.shields.io/badge/Guardrails-7-EF4444)](#-principios-de-diseño) [![Task sizing](https://img.shields.io/badge/Task%20sizing-S%20to%20XL-F97316)](#dimensionamiento-de-tareas)

<br>

<table>
<tr><td align="left">

🧭 &nbsp;¿Tu Agent de programación pierde los límites del producto cuando comienza una nueva sesión?<br>
🪶 &nbsp;¿Un sistema de contexto de nueve archivos resulta pesado para un proyecto individual y bien definido?<br>
📏 &nbsp;¿Las tareas parecen pequeñas hasta que se extienden por varios archivos y horas de trabajo?

</td></tr>
</table>

### ✨ Convierte una conversación de producto en un manual operativo de tres archivos principales.

**Conversar → especificar → inicializar → construir una tarea dimensionada cada vez**

<br>

[🧩 Edición](#-elige-lite) · [✨ Skills](#-dos-skills) · [🗺 Flujo](#-flujo-de-trabajo) · [📦 Archivos](#-tres-archivos-principales-del-proyecto) · [⚡ Instalación](#-instalación) · [🚀 Uso](#-uso) · [🛡 Principios](#-principios-de-diseño) · [⬆️ Full](#full-edition) · [📂 Estructura](#-estructura-del-proyecto) · [📌 Notas](#-notas)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## 🧩 Elige Lite

Lite es la edición compacta de [AI Development Context Framework](../../../docs/lang/README_ES.md). Conserva un archivo de requisitos, una guía para el Agent y una cola de tareas.

| | **Lite** | **[Full](../../../docs/lang/README_ES.md#-elige-una-edición)** |
|---|---|---|
| Skills | `spec-gen-lite`, `project-init-lite` | `spec-gen`, `project-init`, `readme-craft` |
| Archivos del proyecto | 3 archivos principales | 3 archivos principales, hasta 9 cuando se activan |
| Modelo de tareas | Cola por fases con tamaños `[S/M/L/XL]` | Cola priorizada con cabeceras de triaje deterministas |
| Opción adecuada | Proyectos individuales centrados, prototipos y ciclos de entrega cortos | Trabajo con varios módulos, proyectos largos, varias sesiones o entregas de equipo |

Instala una sola edición en cada entorno de programación para mantener claros los activadores de Skill que se solapan.

---

## ✨ Dos Skills

| Skill | Entrada | Salida | Lugar en el flujo |
|-------|---------|--------|-------------------|
| [`spec-gen-lite`](../../skills/spec-gen-lite/) | Conversación de producto y restricciones | Un `SPEC.md` estructurado | Primero: definir el producto |
| [`project-init-lite`](../../skills/project-init-lite/) | Un `SPEC.md` existente | `CLAUDE.md` y `TODO.md` | Segundo: preparar el entorno de programación |

El flujo Lite no tiene runtime de aplicación, servicio en segundo plano ni dependencia externa. Su comportamiento procede de instrucciones Markdown que el Agent de programación lee y sigue.

---

## 🗺 Flujo de trabajo

```mermaid
flowchart LR
    A([Conversar sobre el producto]) --> B[spec-gen-lite]
    B --> C[SPEC.md]
    C --> D[project-init-lite]
    D --> E[CLAUDE.md]
    D --> F[TODO.md]
    E --> G([Agent de programación])
    F --> G
    G --> H[Una tarea]
    H --> I[Autoprueba]
    I --> J[Comprobación de restricciones]
    J --> K[Commit]
    K -. tarea siguiente .-> G
    K --> L([Entrega con foco])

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

[`WORKFLOW.md`](../../WORKFLOW.md) proporciona prompts listos para copiar para requisitos, ejecución de una sola tarea, validación y revisión de fases.

---

## 📦 Tres archivos principales del proyecto

| Archivo | Origen | Propósito |
|---------|--------|-----------|
| `SPEC.md` | `spec-gen-lite` | Vista general del producto, usuarios, módulos, restricciones, necesidades de datos y límites del MVP |
| `CLAUDE.md` | `project-init-lite` | Comportamiento del Agent, restricciones firmes, ciclo de desarrollo, convenciones de código y contexto de sesión |
| `TODO.md` | `project-init-lite` | Cola por fases con etiquetas de esfuerzo y un registro de tareas completadas |

Lite genera siempre los mismos tres archivos principales. Un SPEC de más de 300 líneas solicita documentos de módulo adicionales en `docs/spec/`, mientras que `SPEC.md` sigue siendo el punto de entrada de navegación.

---

## ⚡ Instalación

Da a Claude Code esta instrucción:

> Elimina los cinco directorios de Skills Full y Lite gestionados del ámbito de destino y después instala ambos Skills Lite desde `https://github.com/bycht/ai-dev-context-framework/tree/main/lite/skills`.

<details>
<summary><b>🛠️ Instalación manual</b></summary>

<br>

Clona el repositorio:

```bash
git clone --depth=1 https://github.com/bycht/ai-dev-context-framework.git
```

Instala Lite globalmente para Claude Code y limpia los Skills Full gestionados:

```bash
bash ai-dev-context-framework/scripts/sync-skills.sh lite
```

Instala Lite en el proyecto actual y limpia los Skills Full gestionados:

```bash
mkdir -p .claude/skills
rm -rf .claude/skills/spec-gen .claude/skills/project-init .claude/skills/readme-craft .claude/skills/spec-gen-lite .claude/skills/project-init-lite
cp -r ai-dev-context-framework/lite/skills/* .claude/skills/
```

</details>

Inicia un nuevo turno de Claude Code después de la instalación para actualizar el índice de Skills. Otras herramientas de programación con IA pueden usar directamente los dos archivos `SKILL.md`; la detección y la sintaxis de invocación dependen del host.

---

## 🚀 Uso

### 1. Genera la especificación del producto

```text
/spec-gen-lite
```

También puedes pedirlo con lenguaje natural:

> Convierte nuestra conversación de producto en un SPEC Lite.

El Skill comprueba el nombre del proyecto, los usuarios objetivo, los módulos principales, las decisiones tecnológicas y los límites del MVP antes de escribir `SPEC.md`.

### 2. Inicializa el contexto de tres archivos principales

```text
/project-init-lite
```

El Skill lee `SPEC.md`, escribe `CLAUDE.md` y crea un `TODO.md` por fases con una etiqueta de esfuerzo en cada elemento.

### 3. Ejecuta una tarea a través del ciclo

```text
Inicia el elemento seleccionado de TODO. Trabaja solo en este elemento, actualiza TODO.md, ejecuta las comprobaciones disponibles, compara el resultado con CLAUDE.md e informa de los archivos modificados.
```

Continúa con el siguiente elemento después de comprobar la tarea actual.

---

## 🛡 Principios de diseño

| Principio | Comportamiento de Lite |
|-----------|------------------------|
| **Presupuesto de contexto fijo** | El proyecto se mantiene en tres archivos principales |
| **Límites explícitos del MVP** | `SPEC.md` registra el alcance incluido y aplazado |
| **Foco en una sola tarea** | El ciclo de desarrollo procesa un elemento seleccionado de TODO cada vez |
| **Esfuerzo visible** | Cada tarea recibe una etiqueta `[S]`, `[M]`, `[L]` o `[XL]` |
| **Guardrails a nivel de instrucciones** | `CLAUDE.md` contiene siete reglas para dependencias, alcance, orden de tareas, secretos, errores, comprobaciones y commits |
| **Revisión antes de un trabajo grande** | El trabajo `[L]` es candidato a división; el trabajo `[XL]` exige dividirse y obtener confirmación del usuario |

### Dimensionamiento de tareas

| Etiqueta | Alcance | Duración habitual | Tratamiento |
|----------|---------|------------------|-------------|
| `[S]` | Un cambio pequeño | Menos de 30 minutos | Ejecutar directamente |
| `[M]` | Una función completa | Entre 30 minutos y 2 horas | Ejecutar directamente |
| `[L]` | Varios archivos o rutas lógicas | Entre 2 y 4 horas | Dividir primero cuando resulte útil |
| `[XL]` | Trabajo entre módulos | Más de 4 horas | Dividir primero y solicitar aprobación |

### Siete guardrails

`project-init-lite` coloca estas reglas en el `CLAUDE.md` generado:

1. Añadir únicamente las dependencias indicadas en `SPEC.md`; preguntar antes de añadir otra.
2. Mantener sin cambios los límites del MVP hasta que el usuario apruebe una actualización del alcance.
3. Seguir el orden pendiente registrado en `TODO.md`.
4. Mantener secretos, claves de API y datos sensibles fuera de los archivos fuente.
5. Añadir gestión de errores alrededor de las llamadas externas.
6. Ejecutar los comandos disponibles de lint y pruebas del repositorio después de un cambio.
7. Utilizar mensajes de commit en chino con el formato `type(scope): description`.

Las etiquetas bloqueadas y los guardrails son convenciones de Markdown. Dependen de que el Agent de programación lea y siga las instrucciones; ningún hook de ejecución ni sistema de permisos los impone.

---

<a id="full-edition"></a>

## ⬆️ Pasa a la edición Full

Pasa a la [edición Full](../../../docs/lang/README_ES.md) cuando el proyecto necesite alguna de estas capacidades:

- Decisiones de arquitectura, esquema o interfaz en archivos dedicados
- Seguimiento estructurado de problemas con transiciones de estado e identificadores de módulo
- Registros de decisiones con niveles de reversibilidad
- Entregas de progreso entre sesiones
- Cabeceras de triaje deterministas para conjuntos mayores de tareas y problemas
- Un Skill reutilizable para redactar README

El `SPEC.md` existente sigue siendo útil. Instala los Skills de la edición Full, revisa el SPEC y ejecuta `project-init` para generar el contexto adicional seleccionado por el flujo Full.

---

## 📂 Estructura del proyecto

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

La edición Lite comparte el archivo [`LICENSE`](../../../LICENSE) de la raíz del repositorio. Contiene únicamente instrucciones y material de referencia.

---

## 📌 Notas

- Instala la edición Full o Lite en cada entorno de programación para mantener clara la selección de Skills.
- `project-init-lite` requiere un `SPEC.md` existente y completo.
- Lite conserva tres archivos principales del proyecto; un SPEC grande puede añadir documentos de módulo en `docs/spec/`.
- `scripts/sync-skills.sh lite` limpia los Skills Full gestionados antes de una instalación global de Lite.
- La compatibilidad del host con la detección de Skills y los comandos slash varía.
- El repositorio distribuye carpetas fuente de Skills y no publica versiones `.skill` empaquetadas.
- Revisa los requisitos, las restricciones y las tareas generadas antes de utilizarlos en un proyecto real.

Las incidencias y pull requests se gestionan en el [repositorio principal](https://github.com/bycht/ai-dev-context-framework).

---

<div align="center">

**Mantén el contexto lo bastante pequeño para usarlo y lo bastante explícito para confiar en él.**

<br>

**Licencia MIT** © [bycht](https://github.com/bycht)

</div>
