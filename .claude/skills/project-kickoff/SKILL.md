---
name: project-kickoff
description: Creates the initial repository of a practical project, outside this handbook, with its documentation written before any code - README, PRD, functional and non-functional requirements, architecture, first ADR and roadmap. Use when the user wants to start a project from a track or from their own idea, or asks for a PRD, requirements or the initial docs of a new project (e.g. "quero começar o mini-pix-psp", "crie o repo inicial", "crie o PRD e os requisitos do projeto").
argument-hint: "[projeto de uma trilha | nome e ideia do projeto]"
---

# Project kickoff

Project: $ARGUMENTS (if empty, take it from the conversation; if it is not there either, ask).

The result is a local Git repository with documentation only. Do not generate application code, tests, build files or CI: the user builds the project to learn. Documents are written in Brazilian Portuguese; the repository name, file names and code identifiers are in English.

## 1. Understand the project

- Search for the name in the "Projetos práticos" sections of the tracks in the handbook's `README.md`. If it is there, use its description, its stages (if any) and the track sections it practices as the starting point.
- If it is the user's own idea, choose an English kebab-case name and say which one you chose.
- Ask, in a single round of at most 4 questions, only what changes the documents and cannot be inferred: problem and users, scope of the first version, stack, constraints. Offer a recommended option for each. If the user already gave enough, do not ask.
- Record what you had to assume in the "Premissas" section of the PRD. Never present an assumption as something the user decided.

## 2. Create the repository

- Destination: a sibling directory of this handbook, `../<project-name>`, unless the user gives another path. Never create it inside the handbook.
- If the directory exists and is not empty, stop and ask before writing anything. Never overwrite the user's files.
- Run `git init -b main` in it.

## 3. Write the documents

Read the files in [`templates/`](templates/) and write them to the same paths in the new repository:

| File | Content |
|------|---------|
| `README.md` | What the project is, its status and links to the documents. |
| `docs/prd.md` | Problem, goals, users, scope, metrics, assumptions and risks. |
| `docs/requirements.md` | Business rules (`RN`), functional (`RF`) and non-functional (`RNF`) requirements. |
| `docs/architecture.md` | Context, components, main flow, data, how the `RNF` are met and the test strategy. |
| `docs/adr/0001-<decision>.md` | The first relevant technical decision, normally the stack or the architectural style. |
| `docs/roadmap.md` | Stages that work on their own, each with its requirements and completion criteria. |

Also write a `.gitignore` for the chosen stack, covering `.env` and other secret files.

Replace every `<...>` placeholder and remove the HTML comments, which are instructions for you. Remove an optional section rather than fill it with generic text. Scale to the project: a small one may have 5 `RF` and 3 `RNF`.

Rules for the requirements:

- **RF:** one observable behavior each, with a priority (`Must`, `Should`, `Could`) and acceptance criteria in "Dado / Quando / Então", numbered under the requirement (`RF-01.1`, `RF-01.2`). Each criterion must be specific enough to become one automated test. Include the relevant failure cases, not only the happy path.
- **RNF:** measurable, with a target and a way to verify it. "Deve ser rápido" is not a requirement; "p95 abaixo de 300 ms com 50 req/s, medido com k6" is. Targets the user did not give are proposals: mark them `(proposta)`.
- **IDs** are stable and unique (`RF-01`, `RNF-01`, `RN-01`). The other documents refer to them instead of repeating the text.
- **Tests:** the user writes them, starting each stage with its acceptance tests. The test strategy names the levels and tools for the chosen stack, and each stage of the roadmap is only complete when the criteria of its `Must` requirements have automated tests passing. Do not copy the criteria into `.feature` files unless the user wants to practice BDD.
- Requirements say what the system does, not how. Technology choices go in the architecture and the ADRs, except for constraints imposed by the user or by the study goal.
- Verify against official documentation any claim about a law, standard or external API (LGPD, Pix, OAuth), and link the source. If it could not be verified, say so in "Questões em aberto".
- Use only fictitious data in examples, never real personal data or credentials.

## 4. Check

Before reporting, confirm in the new repository that:

- no placeholder or template comment is left (search for `<!--` and for `<` followed by a letter outside code blocks);
- every `RF` and `RNF` ID used in the other documents exists in `requirements.md`, and no ID, including those of the criteria, is defined twice;
- every `RF` has at least one numbered acceptance criterion, and every stage of the roadmap that has `Must` functional requirements has the acceptance test item;
- every `Must` requirement is in some stage of the roadmap, and nothing listed as out of scope in the PRD appears as a requirement;
- relative links point to files that exist.

## 5. Report

Tell the user, in Portuguese and briefly: the path, the files created, the assumptions and proposed targets to review, the open questions, and the first stage of the roadmap.

Do not commit, create the GitHub repository or push unless asked. If asked to publish, use `gh repo create <name> --source . --push`, private unless the user says public; this needs `gh auth login`. Do not add the project's repository to the tracks.
