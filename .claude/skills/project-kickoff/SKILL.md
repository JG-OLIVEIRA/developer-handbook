---
name: project-kickoff
description: Starts a practical project - writes its specifications in this handbook's specs/ directory before any code (PRD, functional and non-functional requirements, architecture, first ADR and roadmap), creates its repository in repos/ and publishes it as a public GitHub repository. Use when the user wants to start a project from a track or from their own idea, or asks for a PRD, requirements or the initial docs of a new project (e.g. "quero começar o mini-pix-psp", "crie o repo inicial", "crie o PRD e os requisitos do projeto").
argument-hint: "[projeto de uma trilha | nome e ideia do projeto]"
---

# Project kickoff

Project: $ARGUMENTS (if empty, take it from the conversation; if it is not there either, ask).

The result is in two places, both inside this handbook:

- `specs/<project-name>/`: the specifications, tracked by the handbook's Git.
- `repos/<project-name>/`: the project's own Git repository, published as a public GitHub repository. `repos/` is ignored by the handbook's Git.

Do not generate application code, tests, build files or CI: the user builds the project to learn. Documents are written in Brazilian Portuguese; the repository name, file names and code identifiers are in English.

## 1. Understand the project

- Search for the name in the "Projetos práticos" sections of the tracks in the handbook's `README.md`. If it is there, use its description, its stages (if any) and the track sections it practices as the starting point.
- If it is the user's own idea, choose an English kebab-case name and say which one you chose.
- Ask, in a single round of at most 4 questions, only what changes the documents and cannot be inferred: problem and users, scope of the first version, stack, constraints. Offer a recommended option for each. If the user already gave enough, do not ask.
- Record what you had to assume in the "Premissas" section of the PRD. Never present an assumption as something the user decided.

## 2. Check the destinations

Before writing anything:

- Run `gh auth status`. If `gh` is missing or not logged in, say so and continue with the local steps only.
- Run `git check-ignore repos/<project-name>` from the handbook root. If it is not ignored, stop: the project would be tracked by the handbook.
- If `specs/<project-name>` or `repos/<project-name>` exists and is not empty, or `gh repo view <project-name>` finds a repository, stop and ask. Never overwrite the user's files or push to an existing repository.

## 3. Write the documents

Read the files in [`templates/`](templates/). Write those in `templates/specs/` to `specs/<project-name>/`:

| File | Content |
|------|---------|
| `prd.md` | Problem, goals, users, scope, metrics, assumptions and risks. |
| `requirements.md` | Business rules (`RN`), functional (`RF`) and non-functional (`RNF`) requirements. |
| `architecture.md` | Context, components, main flow, data, how the `RNF` are met and the test strategy. |
| `adr/0001-<decision>.md` | The first relevant technical decision, normally the stack or the architectural style. |
| `roadmap.md` | Stages that work on their own, each with its requirements and completion criteria. |

Write to `repos/<project-name>/` only:

- `README.md`, from `templates/repo/README.md`: what the project is, its status and links to the specifications. The links are absolute, because the specifications are in another repository: `<handbook-url>` is the output of `gh repo view --json url --jq .url` run in the handbook root, or comes from `git remote get-url origin`.
- `.gitignore` for the chosen stack, covering `.env` and other secret files.

Do not copy the specifications to the project's repository.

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

Before publishing, confirm in both directories that:

- no placeholder or template comment is left (search for `<!--` and for `<` followed by a letter outside code blocks);
- every `RF` and `RNF` ID used in the other documents exists in `requirements.md`, and no ID, including those of the criteria, is defined twice;
- every `RF` has at least one numbered acceptance criterion, and every stage of the roadmap that has `Must` functional requirements has the acceptance test item;
- every `Must` requirement is in some stage of the roadmap, and nothing listed as out of scope in the PRD appears as a requirement;
- relative links, and the paths under `specs/` in the project's README links, point to files that exist;
- nothing in the files is private or secret: both repositories are public.

## 5. Publish the repository

Creating the public repository is part of this skill and needs no further confirmation, unless the user asked for a local or private one. In `repos/<project-name>/`:

```bash
git init -b main
git add README.md .gitignore
git commit -m "Initial commit"
gh repo create <project-name> --public --source . --push --description "<one sentence in Portuguese>"
```

Confirm with `git remote get-url origin` that the remote is the new repository, not the handbook. If publishing fails, keep the local repository and report the error.

Do not commit or push the handbook unless asked: `specs/<project-name>/` stays as a pending change.

## 6. Report

Tell the user, in Portuguese and briefly: the GitHub URL and the two local paths, the assumptions and proposed targets to review, the open questions, and the first stage of the roadmap. Say that the README links to the specifications only work after the handbook is committed and pushed.

Do not add the project's repository to the tracks.
