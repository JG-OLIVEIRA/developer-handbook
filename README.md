# Developer Handbook

Trilhas de estudo sobre programação, com vídeos, documentação oficial, artigos e projetos práticos, em português sempre que possível. Todo o conteúdo está em um só arquivo: **[CONTENT.md](CONTENT.md)**.

As trilhas são criadas e mantidas com skills do [Claude Code](https://code.claude.com/docs): você diz o que quer aprender, e elas pesquisam os materiais, conferem cada link e escrevem a trilha. Outra skill cria a documentação inicial dos projetos práticos.

## Como estudar

1. Abra o [CONTENT.md](CONTENT.md) e escolha uma trilha na tabela do início.
2. Siga a "Ordem sugerida" da trilha, dos fundamentos à implementação. Vídeos têm 🎥, leituras têm 📄, e `PT` ou `EN` indica o idioma.
3. Em "Projetos práticos", escolha um projeto. A coluna `Seções` mostra o que estudar antes dele.

Para isso não é preciso instalar nada.

## Como criar trilhas e projetos

Instale o Claude Code, o Git e o Python 3.12 ou superior, clone este repositório e abra o Claude Code na raiz dele. O [GitHub CLI](https://cli.github.com) é opcional: com `gh auth login`, as skills enxergam os seus repositórios privados.

| Comando | O que faz |
|---------|-----------|
| `/study-track Redis` | Cria uma trilha sobre o assunto ou amplia a que já o cobre. |
| `/study-track usuario/repositorio` | Identifica os assuntos de um repositório do GitHub e adiciona os que faltam. |
| `/study-track repos` | Analisa os seus repositórios e pergunta quais assuntos adicionar. |
| `/project-kickoff mini-pix-psp` | Cria o repositório de um projeto sugerido em uma trilha. |
| `/project-kickoff API de agendamento para barbearias` | Cria o repositório de uma ideia sua. |

Também funciona pedir em linguagem natural, como "quero aprender Redis" ou "adicione vídeos de Kafka".

- **`study-track`** altera o `CONTENT.md`. Os vídeos são avaliados pelo título e pela descrição, não assistidos, então revise o resultado.
- **`project-kickoff`** cria uma pasta ao lado deste repositório só com a documentação: PRD, requisitos, arquitetura, decisões e etapas de entrega. O código e os testes ficam por sua conta.

Nenhuma das duas faz commit ou publica no GitHub sem você pedir.

## Como editar à mão

O formato das trilhas está no [CLAUDE.md](CLAUDE.md). Depois de editar, confira o formato e, se adicionou links, a trilha alterada:

```bash
python .claude/skills/study-track/scripts/check_format.py
python .claude/skills/study-track/scripts/check_links.py "CONTENT.md#Java"
```
