# Developer Handbook

Um repositório de trilhas de estudo sobre programação, criadas e mantidas com uma skill do [Claude Code](https://code.claude.com/docs). Você diz o que quer aprender, e a skill pesquisa os materiais, confere cada link e escreve a trilha.

Cada pasta da raiz é uma trilha. Dentro dela, o `README.md` traz:

- uma ordem de estudo, dos fundamentos à implementação;
- vídeos (🎥) e leituras (📄), de documentação oficial e de outras fontes, em português sempre que possível, com o idioma indicado por `PT` ou `EN`;
- projetos práticos, do mais simples ao mais completo, para construir em repositórios próprios.

## Como usar a skill de trilhas

Você precisa do Claude Code e do Python 3.12 ou superior. Clone o repositório, abra o Claude Code na raiz e chame a skill `study-track`:

| Comando | O que faz |
|---------|-----------|
| `/study-track Redis` | Cria uma trilha sobre o assunto ou amplia a que já o cobre. |
| `/study-track usuario/repositorio` | Identifica os assuntos de um repositório do GitHub e adiciona os que faltam. |
| `/study-track repos` | Analisa os seus repositórios e pergunta quais assuntos adicionar. |

Também funciona pedir em linguagem natural: "quero aprender Redis", "adicione vídeos de Kafka" ou "criei um repo novo, adicione o assunto".

O [GitHub CLI](https://cli.github.com) é opcional. Com `gh auth login`, a skill também enxerga os seus repositórios privados; sem ele, só os públicos.

## Como começar um projeto

A skill `project-kickoff` cria o repositório inicial de um projeto prático, com a documentação escrita antes do código:

| Comando | O que faz |
|---------|-----------|
| `/project-kickoff mini-pix-psp` | Parte de um projeto sugerido em uma trilha. |
| `/project-kickoff API de agendamento para barbearias` | Parte de uma ideia sua. |

Ela pergunta só o que falta definir e cria uma pasta ao lado deste repositório, com `git init` e estes documentos:

- `README.md`: o que é o projeto e onde está cada documento;
- `docs/prd.md`: problema, objetivos, usuários, escopo, métricas, premissas e riscos;
- `docs/requirements.md`: regras de negócio, requisitos funcionais com critérios de aceite e requisitos não funcionais com metas mensuráveis;
- `docs/architecture.md`: componentes, fluxo principal e dados;
- `docs/adr/`: as decisões técnicas e seus motivos;
- `docs/roadmap.md`: as etapas de entrega.

A skill não gera código, não faz commit e não publica no GitHub sem você pedir. Revise as premissas e as metas marcadas como `(proposta)` antes de começar.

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
