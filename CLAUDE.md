# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Documentation-only repository of study tracks on programming topics, plus articles the user writes to explain and retain what they learned, all in Brazilian Portuguese. There is no application code, build, or test suite; the only code is the two checking scripts of the `study-track` skill. Each topic lives in its own directory with a `README.md` (e.g. `api-security/README.md`), and the root `README.md` explains what the repository is, how to use the `study-track` and `project-kickoff` skills and how they work. It does not list the tracks: update it when a skill's usage or process changes, not when a track does.

## Creating a study track

When the user wants to learn or study a programming subject, or to add or refresh materials in a track, use the `study-track` skill (`.claude/skills/study-track/SKILL.md`). It covers the whole process: scope, search, link verification, writing, and projects.

After any manual edit to a track, run `python .claude/skills/study-track/scripts/check_format.py`.

## Starting a project

When the user wants to start a practical project, or asks for the PRD, requirements or initial docs of a new one, use the `project-kickoff` skill (`.claude/skills/project-kickoff/SKILL.md`). It creates a separate repository next to this one, never inside it. The document templates are in its `templates/` directory.

## Articles

- Articles live in `<track>/articles/<subject-in-english-kebab-case>.md` (e.g. `java/articles/n-plus-one.md`), in the directory of the track they relate to. They do not follow the track format, and `check_format.py` does not check them.
- The user writes them, as a way to learn by explaining. Do not write or rewrite an article unless asked. When asked to review one, point out technical errors, gaps and unclear passages and let the user fix them, keeping their voice.
- Do not list the articles in the root `README.md` or add a section for them to the tracks.

## Track format

- Structure: `# <Assunto>: trilha de estudos`, a one-line description, "Ordem sugerida" (a sentence on the order, the table, and the legend), the numbered sections, and an optional "Leitura geral" at the end for material that fits no section. "Leitura geral" is not in the table.
- Do not add a section listing the user's existing GitHub repositories, and do not mention them in the tracks. Treat what they cover as already implemented: suggest practical projects that are different from them.
- An optional, unnumbered "Projetos práticos" section goes after the numbered sections and before "Leitura geral", and is not in the "Ordem sugerida" table. It has its own table (`Projeto`, `O que construir`, `Seções`), ordered from simplest to most complete, where `Seções` lists the section numbers each project practices; update them when sections are renumbered. Project names are in English kebab-case, in backticks (e.g. `mini-pix-psp`); descriptions are in Portuguese. The project code lives in separate repositories, never here.
- The "Ordem sugerida" table (`#`, `Tema`, `Finalidade`) links to the numbered `##` sections by heading anchor. When adding, renaming, or reordering a section, update the table row, its anchor (accents are kept, e.g. `#1-segurança-de-apis`), and the sentence above the table that says which items are "Fundamentos" and which are "Implementação".
- Each entry has this form, with a trailing `\` as the line break before the description:

  ```markdown
  - 🎥 [Título](url) `PT`\
    Descrição curta em português do que o material cobre.
  ```

- 🎥 marks a video and 📄 a reading; `PT` / `EN` is the language of the linked material. Descriptions are in Portuguese regardless of that language.
- Caveats about an entry go in an indented `> **Nota:** ...` blockquote below its description.
