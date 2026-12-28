# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Documentation-only repository of study tracks on programming topics, all in Brazilian Portuguese. There is no application code, build, or test suite; the only code is the two checking scripts of the `study-track` skill. Project specifications are in `specs/` and project repositories in `repos/` (see "Starting a project"). The tracks are in a single document, `README.md`, in the root, with two parts:

- The introduction: what the project is, the track index (`## Índice`) and how to use it. Except for the index, update it when the usage changes, not when a track does.
- `# Trilhas de estudo`, to the end of the file: all the tracks, one per `##` heading. Do not create a directory or file per track.

## Creating a study track

When the user wants to learn or study a programming subject, or to add or refresh materials in a track, use the `study-track` skill (`.claude/skills/study-track/SKILL.md`). It covers the whole process: scope, search, link verification, writing, and projects.

After any manual edit to a track, run `python .claude/skills/study-track/scripts/check_format.py`.

## Starting a project

When the user wants to start a practical project, or asks for the PRD, requirements or initial docs of a new one, use the `project-kickoff` skill (`.claude/skills/project-kickoff/SKILL.md`). The document templates are in its `templates/` directory. Each project has two parts:

- `specs/<project-name>/`: its specifications (PRD, requirements, architecture, ADRs and roadmap), tracked here. Update them here when the project changes, never in a copy inside the project.
- `repos/<project-name>/`: its own Git repository, public on GitHub, with the code. `repos/` is in `.gitignore`: never track it here. Run the project's Git commands inside its directory.

## Articles

- The user may also write articles to explain and retain what they learned. They live in `articles/<subject-in-english-kebab-case>.md` (e.g. `articles/n-plus-one.md`), created when the first one is written. They do not follow the track format, and `check_format.py` does not check them.
- Do not write or rewrite an article unless asked. When asked to review one, point out technical errors, gaps and unclear passages and let the user fix them, keeping their voice.
- Do not list the articles in `README.md` or add a section for them to the tracks.

## Track format

- The `## Índice` section, at the start of `README.md`, has the index as a list, not a table, with one item per track (`- [Trilha](#anchor): O que cobre.`), in the same order as the tracks. The `# Trilhas de estudo` part starts with the legend. When adding, renaming or reordering a track, update its item and anchor. Tracks are separated by `---`.
- Structure of a track: `## <Assunto>`, a one-line description, `### Ordem sugerida` (a sentence on the order and the table), the numbered `###` sections, and an optional "Leitura geral" at the end for material that fits no section. "Leitura geral" is not in the table.
- Do not add a section listing the user's existing GitHub repositories, and do not mention them in the tracks. Treat what they cover as already implemented: suggest practical projects that are different from them.
- An optional, unnumbered "Projetos práticos" section goes after the numbered sections and before "Leitura geral", and is not in the "Ordem sugerida" table. It has its own table (`Projeto`, `O que construir`, `Seções`), ordered from simplest to most complete, where `Seções` lists the section numbers each project practices; update them when sections are renumbered. Project names are in English kebab-case, in backticks (e.g. `mini-pix-psp`); descriptions are in Portuguese. The project code lives in its own repository in `repos/`, never tracked here.
- The "Ordem sugerida" table (`#`, `Tema`, `Finalidade`) links to the numbered `###` sections by heading anchor. When adding, renaming, or reordering a section, update the table row, its anchor (accents are kept, e.g. `#1-segurança-de-apis`), and the sentence above the table that says which items are "Fundamentos" and which are "Implementação".
- Links between tracks use the anchor of the track heading (e.g. `[Java](#java)`). Headings that are linked must be unique in the whole file, because GitHub adds a suffix to the anchor of a repeated one: if a number and name are already used in another track, choose a more specific name.
- Each entry has this form, with a trailing `\` as the line break before the description:

  ```markdown
  - 🎥 [Título](url) `PT`\
    Descrição curta em português do que o material cobre.
  ```

- 🎥 marks a video and 📄 a reading; `PT` / `EN` is the language of the linked material. Descriptions are in Portuguese regardless of that language.
- Caveats about an entry go in an indented `> **Nota:** ...` blockquote below its description.
