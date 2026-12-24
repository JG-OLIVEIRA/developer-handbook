# Developer Handbook

Um repositório de trilhas de estudo sobre programação, criadas e mantidas com skills do [Claude Code](https://code.claude.com/docs). Você diz o que quer aprender, e uma skill pesquisa os materiais, confere cada link e escreve a trilha. Outra cria o repositório inicial dos projetos práticos, com PRD e requisitos.

Cada pasta da raiz é uma trilha. Dentro dela, o `README.md` traz:

- uma ordem de estudo, dos fundamentos à implementação;
- vídeos (🎥) e leituras (📄), de documentação oficial e de outras fontes, em português sempre que possível, com o idioma indicado por `PT` ou `EN`;
- projetos práticos, do mais simples ao mais completo, para construir em repositórios próprios.

A pasta `articles/` de uma trilha, quando existe, guarda artigos que eu escrevo para explicar e fixar o que aprendi. Eles são escritos por mim, não pelas skills.

## Passo a passo

Do assunto novo ao projeto pronto para começar, com uma skill em cada etapa:

| Passo | O que fazer | Skill |
|-------|-------------|-------|
| 1 | [Preparar o ambiente](#passo-1-prepare-o-ambiente) | |
| 2 | [Criar a trilha](#passo-2-crie-a-trilha) | `/study-track` |
| 3 | [Estudar e escolher um projeto](#passo-3-estude-e-escolha-um-projeto) | |
| 4 | [Criar o repositório do projeto](#passo-4-crie-o-repositório-do-projeto) | `/project-kickoff` |
| 5 | [Revisar e construir](#passo-5-revise-e-construa) | |

### Passo 1: prepare o ambiente

1. Instale o Claude Code, o Git e o Python 3.12 ou superior.
2. Clone este repositório e abra o Claude Code na raiz dele.
3. Opcional: instale o [GitHub CLI](https://cli.github.com) e rode `gh auth login`. Com ele, as skills enxergam os seus repositórios privados e podem publicar projetos quando você pedir.

### Passo 2: crie a trilha

Chame a skill `study-track` com o que você quer aprender:

| Comando | O que faz |
|---------|-----------|
| `/study-track Redis` | Cria uma trilha sobre o assunto ou amplia a que já o cobre. |
| `/study-track usuario/repositorio` | Identifica os assuntos de um repositório do GitHub e adiciona os que faltam. |
| `/study-track repos` | Analisa os seus repositórios e pergunta quais assuntos adicionar. |

Também funciona pedir em linguagem natural: "quero aprender Redis" ou "adicione vídeos de Kafka".

Se a trilha que você quer já existe, vá direto ao passo 3.

### Passo 3: estude e escolha um projeto

1. Abra o `README.md` da pasta da trilha e siga a "Ordem sugerida".
2. Em "Projetos práticos", escolha um projeto. A coluna `Seções` mostra o que estudar antes dele.

### Passo 4: crie o repositório do projeto

Chame a skill `project-kickoff` com o projeto escolhido ou com uma ideia sua:

| Comando | O que faz |
|---------|-----------|
| `/project-kickoff mini-pix-psp` | Parte de um projeto sugerido em uma trilha. |
| `/project-kickoff API de agendamento para barbearias` | Parte de uma ideia sua. |

Ela pergunta só o que falta definir e cria uma pasta ao lado deste repositório, com `git init`, um `.gitignore` e estes documentos:

| Arquivo | Conteúdo |
|---------|----------|
| `README.md` | O que é o projeto e onde está cada documento. |
| `docs/prd.md` | Problema, objetivos, usuários, escopo, métricas, premissas e riscos. |
| `docs/requirements.md` | Regras de negócio, requisitos funcionais com critérios de aceite e requisitos não funcionais. |
| `docs/architecture.md` | Componentes, fluxo principal, dados e estratégia de testes. |
| `docs/adr/` | Decisões técnicas e seus motivos. |
| `docs/roadmap.md` | Etapas de entrega. |

### Passo 5: revise e construa

1. Revise as premissas do PRD e as metas marcadas como `(proposta)` nos requisitos.
2. Faça o primeiro commit. A skill não faz commit nem publica no GitHub sem você pedir.
3. Abra a pasta do projeto e comece pela etapa 1 do `docs/roadmap.md`.
4. Em cada etapa, escreva primeiro os testes de aceite a partir dos critérios de `docs/requirements.md` (`RF-01.1`, `RF-01.2`), veja-os falhar e implemente até passarem.

O código e os testes ficam por sua conta: a skill só escreve a documentação.

## O que acontece por trás dos panos

Ao criar ou ampliar uma trilha com a `study-track`:

1. **Origem do assunto.** Se você indicou um repositório, a skill lê o README, as linguagens e as dependências dele, sem executar o código, e compara os assuntos com as trilhas existentes.
2. **Escopo.** Ela decide entre ampliar uma trilha e criar outra, e divide o assunto em seções, geralmente de 3 a 9, em que cada uma depende apenas das anteriores.
3. **Busca.** Procura vídeos no YouTube, documentação oficial e materiais não oficiais, como guias, tutoriais e artigos, primeiro em português, com 2 ou 3 candidatos para cada vaga.
4. **Verificação.** O script `check_links.py` abre os links e mostra dados como título, idioma, canal, data e descrição. O que não abre ou não corresponde ao assunto é descartado, assim como materiais não oficiais copiados, desatualizados ou que contradizem a documentação oficial.
5. **Escrita.** Ficam de 2 a 4 materiais por seção, com a fonte das leituras não oficiais identificada e descrições baseadas no que foi verificado, e de 3 a 5 projetos práticos diferentes do que você já tem no GitHub.
6. **Conferência.** O script `check_format.py` valida a numeração, as âncoras e o formato das entradas. No fim, a skill resume o que mudou e o que não conseguiu confirmar.

Os vídeos são avaliados pelo título e pela descrição, não assistidos. A skill também não faz commit sem você pedir: revise o resultado antes.

## Onde fica cada coisa

| Arquivo | Papel |
|---------|-------|
| [`study-track/SKILL.md`](.claude/skills/study-track/SKILL.md) | O processo de criação das trilhas. |
| [`project-kickoff/SKILL.md`](.claude/skills/project-kickoff/SKILL.md) | O processo de criação do repositório de um projeto. |
| [`project-kickoff/templates/`](.claude/skills/project-kickoff/templates) | Os modelos dos documentos do projeto. |
| [`CLAUDE.md`](CLAUDE.md) | O formato das trilhas e as regras do repositório. |
| [`check_links.py`](.claude/skills/study-track/scripts/check_links.py) | Mostra o que cada link realmente é. |
| [`check_format.py`](.claude/skills/study-track/scripts/check_format.py) | Confere o formato de todas as trilhas. |

Os scripts também podem ser usados sem a skill:

```bash
python .claude/skills/study-track/scripts/check_links.py java/README.md
python .claude/skills/study-track/scripts/check_format.py
```
