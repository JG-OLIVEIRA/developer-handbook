# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Documentation-only repository of study tracks on programming topics, written in Brazilian Portuguese. There is no source code, build, linter, or test suite. Each topic lives in its own directory with a `README.md` (e.g. `api-security/README.md`); there is no root README.

## Creating a study track

When the user says they want to learn or study a programming subject, build a study track for it modeled on `api-security/README.md`:

1. If the subject is too broad to scope, or the user's level or goal would change the selection, ask briefly first. Otherwise proceed.
2. Check whether an existing track already covers the subject; if so, extend it instead of creating another.
3. Search the web for materials. Never write links from memory: include only URLs found in the search, and confirm that each one opens and that its title, language, and content match the entry. If something could not be confirmed, tell the user.
4. Prefer a few good materials per section over long lists. Look for Portuguese material first, and use English when it is better or the only option. Favor official documentation for readings.
5. Order sections from fundamentals to implementation, so each one relies only on earlier ones.
6. Save it to `<topic-in-english-kebab-case>/README.md`.

## Track format

- Structure: `# <Assunto>: trilha de estudos`, a one-line description, "Ordem sugerida" (a sentence on the order, the table, and the legend), the numbered sections, and an optional "Leitura geral" at the end for material that fits no section. "Leitura geral" is not in the table.
- An optional, unnumbered "Repositórios" section goes after the numbered sections and before "Projetos práticos", and is not in the "Ordem sugerida" table. It links the user's existing GitHub repositories that practice the subject, in a table (`Repositório`, `O que pratica`, `Seções`). Describe only what the repository's code actually does, and update the section numbers when sections are renumbered.
- An optional, unnumbered "Projetos práticos" section goes after the numbered sections and before "Leitura geral", and is not in the "Ordem sugerida" table. It has its own table (`Projeto`, `O que construir`, `Seções`), ordered from simplest to most complete, where `Seções` lists the section numbers each project practices; update them when sections are renumbered. Project names are in English kebab-case, in backticks (e.g. `mini-pix-psp`); descriptions are in Portuguese. The project code lives in separate repositories, never here.
- The "Ordem sugerida" table (`#`, `Tema`, `Finalidade`) links to the numbered `##` sections by heading anchor. When adding, renaming, or reordering a section, update the table row, its anchor (accents are kept, e.g. `#1-segurança-de-apis`), and the sentence above the table that says which items are "Fundamentos" and which are "Implementação".
- Each entry has this form, with a trailing `\` as the line break before the description:

  ```markdown
  - 🎥 [Título](url) `PT`\
    Descrição curta em português do que o material cobre.
  ```

- 🎥 marks a video and 📄 a reading; `PT` / `EN` is the language of the linked material. Descriptions are in Portuguese regardless of that language.
- Caveats about an entry go in an indented `> **Nota:** ...` blockquote below its description.
