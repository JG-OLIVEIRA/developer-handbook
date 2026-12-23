# Developer Handbook

Trilhas de estudo sobre programação, com vídeos e leituras selecionados, em português sempre que possível, e projetos práticos para aplicar cada assunto.

## Trilhas

### Linguagens e desenvolvimento

| Trilha | O que cobre |
|--------|-------------|
| [Java](java/README.md) | Orientação a objetos, Maven, APIs REST com Spring Boot e JavaFX. |
| [Python](python/README.md) | Fundamentos, funções, Tkinter, consumo de APIs e Streamlit. |
| [Desenvolvimento web](web-development/README.md) | JavaScript, TypeScript, Next.js e Supabase. |

### Arquitetura e sistemas distribuídos

| Trilha | O que cobre |
|--------|-------------|
| [Arquitetura de software](software-architecture/README.md) | Estilos, ADR e C4, DDD, hexagonal, monólito modular, eventos e ArchUnit. |
| [Microsserviços](microservices/README.md) | API Gateway, resiliência e observabilidade. |
| [Mensageria](messaging/README.md) | Filas e eventos, RabbitMQ, Kafka, Avro e Schema Registry. |

### Segurança, infraestrutura e ferramentas

| Trilha | O que cobre |
|--------|-------------|
| [Segurança de APIs](api-security/README.md) | OWASP, OAuth2, JWT, mTLS, rate limit, Pix, segredos e LGPD. |
| [DevOps](devops/README.md) | Docker, GitHub Actions, Kubernetes, AWS e Terraform. |
| [Claude Code](claude-code/README.md) | Primeiros passos, skills, subagentes, hooks e plugins. |

## Por onde começar

Para backend com Java, uma boa sequência é:

1. [Java](java/README.md)
2. [Arquitetura de software](software-architecture/README.md)
3. [Mensageria](messaging/README.md)
4. [Microsserviços](microservices/README.md)
5. [Segurança de APIs](api-security/README.md)

[DevOps](devops/README.md) pode ser estudada em paralelo, a partir do momento em que você tiver uma API para publicar. As trilhas de Python, desenvolvimento web e Claude Code são independentes.

## Como usar uma trilha

- Siga a tabela "Ordem sugerida": cada seção depende apenas das anteriores.
- Ao terminar as seções indicadas em um projeto prático, construa o projeto em um repositório próprio antes de seguir.
- Nas listas, 🎥 é vídeo, 📄 é leitura, e `PT` ou `EN` é o idioma do material.

## Como criar ou ampliar uma trilha

O repositório inclui uma skill do [Claude Code](https://code.claude.com/docs) que busca os materiais, confere os links, escreve a trilha e atualiza este índice. Com o Claude Code aberto na raiz do projeto:

```text
/study-track Redis
```

Também funciona pedir em linguagem natural, como "quero aprender Redis".

Os scripts de verificação podem ser usados separadamente e só precisam do Python 3.12 ou superior:

```bash
# Mostra título, idioma e conteúdo de cada link de uma trilha
python .claude/skills/study-track/scripts/check_links.py java/README.md

# Confere o formato de todas as trilhas e deste índice
python .claude/skills/study-track/scripts/check_format.py
```
