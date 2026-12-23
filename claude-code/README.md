# Claude Code: trilha de estudos

Materiais de estudo sobre o Claude Code, do primeiro projeto às extensões.

## Ordem sugerida

Siga a ordem da tabela: o item 1 cobre os fundamentos; os itens 2 a 4, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Primeiros passos](#1-primeiros-passos) | Fundamentos |
| 2 | [Formas de estender](#2-formas-de-estender) | Implementação |
| 3 | [Skills e subagentes](#3-skills-e-subagentes) | Implementação |
| 4 | [Hooks e plugins](#4-hooks-e-plugins) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Primeiros passos

- 🎥 [Claude Code Tutorial Completo em Português: do zero ao primeiro projeto](https://www.youtube.com/watch?v=Vo5ePeM3C3U) `PT`\
  Instalação, comandos essenciais e configuração de um `CLAUDE.md`.
- 🎥 [Claude Code na prática](https://www.youtube.com/watch?v=up0mBlQVYuE) `PT`\
  Modos, comandos, skills, modelos e tokens.

## 2. Formas de estender

- 📄 [Extend Claude Code](https://code.claude.com/docs/en/features-overview) `EN`\
  Quando usar `CLAUDE.md`, skills, subagentes, MCP e hooks, e o custo de contexto de cada um.

## 3. Skills e subagentes

- 📄 [Extend Claude with skills](https://code.claude.com/docs/en/skills) `EN`\
  Criação, configuração e avaliação de skills.
- 📄 [Create custom subagents](https://code.claude.com/docs/en/sub-agents) `EN`\
  Criação e configuração de subagentes, com exemplos.

## 4. Hooks e plugins

- 📄 [Interceptar e controlar o comportamento do agente com hooks](https://code.claude.com/docs/pt/agent-sdk/hooks) `PT`\
  Hooks disponíveis, configuração e exemplos.
  > **Nota:** a página trata dos hooks no Agent SDK.
- 📄 [Referência de manifesto de plugin](https://code.claude.com/docs/pt/plugins/manifest-reference) `PT`\
  Campos e regras do arquivo de manifesto de um plugin.

---

## Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `commit-guard` | Hook que bloqueia commits com segredos ou direto na `main`, com a configuração versionada no projeto. | 1 e 4 |
| `release-notes-skill` | Skill que lê o histórico do Git e escreve as notas da versão em um formato fixo, com um script de apoio. | 2 e 3 |
| `review-crew` | Subagentes de segurança, testes e legibilidade que revisam um diff e entregam um relatório único. | 2 e 3 |
| `team-toolkit-plugin` | Plugin que reúne skills, subagentes e hooks e pode ser instalado em qualquer projeto. | 1 a 4 |
