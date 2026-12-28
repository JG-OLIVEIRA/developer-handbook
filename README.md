# Developer Handbook

Trilhas de estudo sobre programação, com vídeos, documentação oficial, artigos e projetos práticos, em português sempre que possível. Todo o conteúdo está neste arquivo.

As trilhas são criadas e mantidas com skills do [Claude Code](https://code.claude.com/docs): você diz o que quer aprender, e elas pesquisam os materiais, conferem cada link e escrevem a trilha. Outra skill escreve as especificações dos projetos práticos e cria o repositório de cada um.

## Índice

| Trilha | O que cobre |
|--------|-------------|
| [Fundamentos de backend](#fundamentos-de-backend) | A base comum a qualquer backend: internet, Git, estilos de API, HTTPS, cache HTTP, senhas, tempo real e servidores web. |
| [Java](#java) | A linguagem Java e suas principais APIs, o build com Maven e Gradle, APIs REST com Spring Boot e Quarkus, persistência com JPA e interfaces gráficas com JavaFX. |
| [Bancos de dados](#bancos-de-dados) | Modelagem relacional, transações, índices, bancos NoSQL, busca textual e distribuição de dados. |
| [Testes e qualidade de software](#testes-e-qualidade-de-software) | Testes automatizados e qualidade de código em Java, do TDD aos testes de carga e benchmarks. |
| [Concorrência em Java](#concorrência-em-java) | Threads, sincronização, execução assíncrona, virtual threads e programação reativa em Java. |
| [Desenvolvimento web](#desenvolvimento-web) | Desenvolvimento web, do JavaScript puro ao React e ao Next.js com Supabase. |
| [Arquitetura de software](#arquitetura-de-software) | Princípios e padrões de projeto, estilos de arquitetura, modelagem de domínio e organização do código, com exemplos em Java e Spring Boot. |
| [Segurança de APIs](#segurança-de-apis) | Segurança de APIs com Spring Boot. |
| [Mensageria](#mensageria) | Comunicação assíncrona com RabbitMQ e Kafka em Spring Boot. |
| [Microsserviços](#microsserviços) | Microsserviços com Spring Boot: gateway, resiliência e observabilidade. |
| [DevOps](#devops) | Containers, CI/CD, Kubernetes e infraestrutura como código na AWS. |
| [System design](#system-design) | Como projetar sistemas escaláveis, disponíveis e resilientes, dos conceitos aos estudos de caso. |
| [IA com Java](#ia-com-java) | Como integrar modelos de linguagem a aplicações Java com LangChain4j: RAG, agentes, MCP, segurança e observabilidade. |
| [Python](#python) | Python, dos fundamentos aos dashboards com Streamlit. |
| [Claude Code](#claude-code) | O Claude Code, do primeiro projeto às extensões. |

## Como estudar

1. Escolha uma trilha na [tabela do índice](#índice).
2. Siga a "Ordem sugerida" da trilha, dos fundamentos à implementação. Vídeos têm 🎥, leituras têm 📄, e `PT` ou `EN` indica o idioma.
3. Em "Projetos práticos", escolha um projeto. A coluna `Seções` mostra o que estudar antes dele.

Para isso não é preciso instalar nada.

## Como criar trilhas e projetos

Instale o Claude Code, o Git e o Python 3.12 ou superior, clone este repositório e abra o Claude Code na raiz dele. Instale também o [GitHub CLI](https://cli.github.com) e rode `gh auth login`: ele é necessário para publicar os projetos e permite que as skills enxerguem os seus repositórios privados.

| Comando | O que faz |
|---------|-----------|
| `/study-track Redis` | Cria uma trilha sobre o assunto ou amplia a que já o cobre. |
| `/study-track usuario/repositorio` | Identifica os assuntos de um repositório do GitHub e adiciona os que faltam. |
| `/study-track repos` | Analisa os seus repositórios e pergunta quais assuntos adicionar. |
| `/project-kickoff mini-pix-psp` | Cria as especificações e o repositório de um projeto sugerido em uma trilha. |
| `/project-kickoff API de agendamento para barbearias` | Cria as especificações e o repositório de uma ideia sua. |

Também funciona pedir em linguagem natural, como "quero aprender Redis" ou "adicione vídeos de Kafka".

- **`study-track`** altera as trilhas deste `README.md`. Os vídeos são avaliados pelo título e pela descrição, não assistidos, então revise o resultado.
- **`project-kickoff`** escreve o PRD, os requisitos, a arquitetura, as decisões e as etapas de entrega, e publica o repositório do projeto só com um README e um `.gitignore`. O código e os testes ficam por sua conta.

| Pasta | Conteúdo |
|-------|----------|
| `specs/<projeto>/` | Especificações do projeto, versionadas neste repositório. |
| `repos/<projeto>/` | Repositório Git do projeto, com o código. A pasta `repos/` é ignorada pelo Git deste repositório. |

O repositório do projeto é criado como **público** no GitHub; se quiser um privado ou só local, avise ao pedir. As mudanças neste repositório, incluindo trilhas e especificações, só recebem commit se você pedir.

## Como editar à mão

O formato das trilhas está no [CLAUDE.md](CLAUDE.md). Depois de editar, confira o formato e, se adicionou links, a trilha alterada:

```bash
python .claude/skills/study-track/scripts/check_format.py
python .claude/skills/study-track/scripts/check_links.py "README.md#Java"
```

---

# Trilhas de estudo

Escolha uma trilha no [índice](#índice) e siga a "Ordem sugerida" dela.

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## Fundamentos de backend

Materiais de estudo sobre a base comum a qualquer backend: internet, Git, estilos de API, HTTPS, cache HTTP, senhas, tempo real e servidores web.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 6 cobrem os fundamentos; os itens 7 a 10, a implementação. Depois, continue nas trilhas de [bancos de dados](#bancos-de-dados), [segurança de APIs](#segurança-de-apis), [testes](#testes-e-qualidade-de-software) e [system design](#system-design).

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Internet, DNS e HTTP](#1-internet-dns-e-http) | Fundamentos |
| 2 | [Git](#2-git) | Fundamentos |
| 3 | [Design de APIs REST](#3-design-de-apis-rest) | Fundamentos |
| 4 | [GraphQL e gRPC](#4-graphql-e-grpc) | Fundamentos |
| 5 | [HTTPS e CORS](#5-https-e-cors) | Fundamentos |
| 6 | [Aplicação de doze fatores](#6-aplicação-de-doze-fatores) | Fundamentos |
| 7 | [Cache HTTP](#7-cache-http) | Implementação |
| 8 | [Armazenamento de senhas](#8-armazenamento-de-senhas) | Implementação |
| 9 | [Comunicação em tempo real](#9-comunicação-em-tempo-real) | Implementação |
| 10 | [Servidor web com Nginx](#10-servidor-web-com-nginx) | Implementação |

### 1. Internet, DNS e HTTP

- 🎥 [Entenda como o HTTP e o HTTPS funcionam](https://www.youtube.com/watch?v=z9zdf63NV1I) `PT`\
  O caminho completo de uma requisição: DNS, conexão TCP, handshake TLS, resposta e renderização.
- 🎥 [Como funciona a Web? A internet por baixo dos panos](https://www.youtube.com/watch?v=B2IWlnJ_dt0) `PT`\
  Modelo cliente-servidor, protocolo HTTP e uma requisição montada à mão.
- 📄 [Uma visão geral do HTTP (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Guides/Overview) `PT`\
  Componentes, conexões, mensagens e o que pode ser controlado pelo HTTP.
- 📄 [O que é o DNS? (AWS)](https://aws.amazon.com/pt/route53/what-is-dns/) `PT`\
  DNS autoritativo e recursivo e como uma consulta chega até a aplicação.

### 2. Git

- 🎥 [Trabalhando com branches: merge, squash e rebase](https://www.youtube.com/watch?v=8znk5eDbVGA) `PT`\
  Criação de branches e a diferença entre as três formas de integrar mudanças.
- 📄 [Pro Git](https://git-scm.com/book/pt-br/v2) `PT`\
  Livro oficial e gratuito, dos primeiros passos ao funcionamento interno do Git.
- 📄 [Rebase (Pro Git)](https://git-scm.com/book/pt-br/v2/Ramifica%C3%A7%C3%A3o-Branching-no-Git-Rebase-Rebasing) `PT`\
  Como o rebase funciona, seus perigos e a comparação com o merge.

### 3. Design de APIs REST

- 🎥 [Richardson Maturity Model: avalie a maturidade da sua API REST](https://www.youtube.com/watch?v=rOs0EOrKdRI) `PT`\
  Os quatro níveis de maturidade e o que cada um exige de uma API.
- 📄 [Práticas recomendadas de design de API Web (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/best-practices/api-design) `PT`\
  URIs, métodos, paginação, respostas parciais, HATEOAS e versionamento.

### 4. GraphQL e gRPC

- 🎥 [O que é uma boa API? A diferença entre REST, gRPC e GraphQL](https://www.youtube.com/watch?v=1wIeb5Yjcqw) `PT`\
  O que direciona o design de cada estilo e como fazer boas APIs em cada um.
- 📄 [Introduction to GraphQL](https://graphql.org/learn/introduction/) `EN`\
  Documentação oficial. Sistema de tipos, consultas sob medida e evolução sem versões.
- 📄 [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) `EN`\
  Documentação oficial. Definição de serviços e uso de Protocol Buffers.

### 5. HTTPS e CORS

- 🎥 [Como funcionam certificados SSL/TLS e mTLS na prática](https://www.youtube.com/watch?v=fpQ_nPlkmDc) `PT`\
  Requisições com HTTP, HTTPS e mTLS usando uma autoridade certificadora própria.
- 🎥 [Como funciona o CORS na prática](https://www.youtube.com/watch?v=1V1qkh6K8Gg) `PT`\
  O que é uma requisição entre origens e por que o navegador a bloqueia.
- 📄 [Cross-Origin Resource Sharing (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Guides/CORS) `PT`\
  Requisições simples, com pré-envio e com credenciais, e os cabeçalhos envolvidos.

### 6. Aplicação de doze fatores

- 🎥 [12 Factor App (Dicionário do Programador)](https://www.youtube.com/watch?v=Xayg7f2utgk) `PT`\
  Resumo do manifesto e do problema que cada fator resolve.
- 📄 [The Twelve-Factor App](https://12factor.net/pt_br/) `PT`\
  Texto original traduzido: configuração no ambiente, processos sem estado, logs e os demais fatores.

### 7. Cache HTTP

- 📄 [HTTP caching (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Guides/Caching) `PT`\
  Caches privados e compartilhados, `max-age`, `ETag`, revalidação e padrões comuns.
- 📄 [O que é uma CDN? (AWS)](https://aws.amazon.com/pt/what-is/cdn/) `PT`\
  Como o cache distribuído reduz latência e banda e que conteúdo pode ser entregue assim.

### 8. Armazenamento de senhas

- 🎥 [BCrypt: o jeito correto e seguro de armazenar senhas](https://www.youtube.com/watch?v=sCaVLljP17w) `PT`\
  As características do bcrypt e seu uso em um exemplo com Ruby.
  > **Nota:** é de 2018. O conceito continua válido, mas siga a OWASP para escolher o algoritmo e os parâmetros.
- 📄 [Password Storage Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) `EN`\
  Hash e criptografia, salt, pepper e parâmetros de Argon2id, scrypt, bcrypt e PBKDF2.

### 9. Comunicação em tempo real

- 🎥 [WebSocket, SSE e polling: atualizações em tempo real](https://www.youtube.com/watch?v=KSCKg_ygFI4) `PT`\
  Compara as quatro técnicas e trata de pub/sub entre servidores e usuários offline.
- 📄 [Usando eventos enviados pelo servidor (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/API/Server-sent_events/Using_server-sent_events) `PT`\
  Recebimento, envio, formato do fluxo e tratamento de erros em SSE.
- 📄 [WebSockets (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/API/WebSockets_API) `PT`\
  Ponto de partida para as interfaces, os guias e as ferramentas de WebSocket.

### 10. Servidor web com Nginx

- 🎥 [Proxy reverso e load balancer com NGINX](https://www.youtube.com/watch?v=bFZurhL14LA) `PT`\
  Os conceitos do zero e a implementação dos dois com NGINX.
- 📄 [Beginner's Guide (nginx)](https://nginx.org/en/docs/beginners_guide.html) `EN`\
  Guia oficial. Estrutura da configuração, arquivos estáticos e um proxy simples.
- 📄 [Configuring HTTPS servers (nginx)](https://nginx.org/en/docs/http/configuring_https_servers.html) `EN`\
  Documentação oficial sobre certificados e configuração de HTTPS.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `raw-http-server` | Servidor HTTP escrito sobre sockets, sem framework, que interpreta requisições, serve arquivos e responde `304` a partir do `ETag`. | 1 e 7 |
| `commit-graph-viewer` | Ferramenta de terminal que lê um repositório Git e desenha o grafo de commits, destacando merges e branches já integradas. | 2 |
| `three-style-library` | O mesmo acervo de filmes exposto em REST, GraphQL e gRPC, com um relatório que compara tamanho das respostas e número de chamadas. | 3 e 4 |
| `live-poll` | Enquete ao vivo com resultados por SSE, funcionando com duas instâncias da aplicação atrás do Nginx. | 3, 6, 9 e 10 |
| `paste-bin` | Serviço de textos compartilhados com senha opcional, cache HTTP correto para conteúdo público e privado, HTTPS no Nginx e configuração só por ambiente. | 1 a 3 e 5 a 10 |

---

## Java

Materiais de estudo sobre a linguagem Java e suas principais APIs, o build com Maven e Gradle, APIs REST com Spring Boot e Quarkus, persistência com JPA e interfaces gráficas com JavaFX.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 12 cobrem os fundamentos; os itens 13 a 21, a implementação. Os itens 1 a 6 tratam da linguagem, e os itens 10 a 13 formam uma sequência sobre relacionamentos e o problema N+1. Os itens 19 e 20 apresentam o Quarkus como alternativa ao Spring Boot. O item 21 só depende dos itens 1 e 7, então pode ser feito antes ou deixado de lado se o foco for backend. Para se aprofundar, siga para as trilhas de [concorrência em Java](#concorrência-em-java), [testes](#testes-e-qualidade-de-software), [bancos de dados](#bancos-de-dados) e [IA com Java](#ia-com-java).

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Orientação a objetos](#1-orientação-a-objetos) | Fundamentos |
| 2 | [Coleções](#2-coleções) | Fundamentos |
| 3 | [Exceções](#3-exceções) | Fundamentos |
| 4 | [Lambdas, streams e Optional](#4-lambdas-streams-e-optional) | Fundamentos |
| 5 | [Arquivos e datas](#5-arquivos-e-datas) | Fundamentos |
| 6 | [Reflection e anotações](#6-reflection-e-anotações) | Fundamentos |
| 7 | [Maven e Gradle](#7-maven-e-gradle) | Fundamentos |
| 8 | [API REST com Spring Boot](#8-api-rest-com-spring-boot) | Fundamentos |
| 9 | [Persistência com JPA e MongoDB](#9-persistência-com-jpa-e-mongodb) | Fundamentos |
| 10 | [Relacionamentos entre entidades](#10-relacionamentos-entre-entidades) | Fundamentos |
| 11 | [Carregamento lazy e eager](#11-carregamento-lazy-e-eager) | Fundamentos |
| 12 | [Problema N+1](#12-problema-n1) | Fundamentos |
| 13 | [Estratégias de busca com JPA](#13-estratégias-de-busca-com-jpa) | Implementação |
| 14 | [Transações com Spring](#14-transações-com-spring) | Implementação |
| 15 | [Migrações com Flyway](#15-migrações-com-flyway) | Implementação |
| 16 | [Validação e tratamento de erros](#16-validação-e-tratamento-de-erros) | Implementação |
| 17 | [Documentação com OpenAPI](#17-documentação-com-openapi) | Implementação |
| 18 | [Testes de integração](#18-testes-de-integração) | Implementação |
| 19 | [API REST com Quarkus](#19-api-rest-com-quarkus) | Implementação |
| 20 | [Quarkus nativo, resiliente e testado](#20-quarkus-nativo-resiliente-e-testado) | Implementação |
| 21 | [Interfaces gráficas com JavaFX](#21-interfaces-gráficas-com-javafx) | Implementação |

### 1. Orientação a objetos

- 🎥 [Curso de Java: Introdução à Orientação a Objetos](https://www.youtube.com/watch?v=cVQ3bGsBvQY) `PT`\
  Classes, objetos, atributos, métodos e instâncias.

### 2. Coleções

- 🎥 [Collections: Set, List e Map](https://www.youtube.com/watch?v=IlqsQRUpkCk) `PT`\
  Aula longa sobre a utilidade de cada uma das três interfaces.
- 📄 [The Collections Framework (Dev.java)](https://dev.java/learn/api/collections-and-streams/collections-framework/) `EN`\
  Série oficial sobre listas, conjuntos, filas e mapas.

### 3. Exceções

- 🎥 [O que são checked e unchecked exceptions?](https://www.youtube.com/watch?v=U2_qUtQvtGk) `PT`\
  Como criar e tratar cada um dos dois tipos.
- 📄 [Annotations and Exceptions (Dev.java)](https://dev.java/learn/language/annotations-exceptions/) `EN`\
  Guia oficial. Índice das páginas sobre exceções e anotações.

### 4. Lambdas, streams e Optional

- 🎥 [Java 8: Lambda expressions and functional interfaces](https://www.youtube.com/watch?v=i2pqqxN89Xs) `EN`\
  O que são lambdas e as interfaces funcionais que as tornam possíveis.
- 📄 [Lambda Expressions (Dev.java)](https://dev.java/learn/language/fp/lambdas/) `EN`\
  Série oficial, da primeira lambda a method references e comparadores.
- 📄 [The Stream API (Dev.java)](https://dev.java/learn/api/collections-and-streams/streams/) `EN`\
  Série oficial. Map-filter-reduce, collectors, `Optional` e streams paralelos.

### 5. Arquivos e datas

- 🎥 [Java NIO Path and Files Explained](https://www.youtube.com/watch?v=H5HRb_MR1xg) `EN`\
  Leitura, escrita e criação de pastas com `Path` e `Files`.
- 🎥 [Entenda LocalDate, LocalTime e LocalDateTime](https://www.youtube.com/watch?v=AcM9mNeaESs) `PT`\
  As classes de data e hora que não trabalham com fuso horário.
- 📄 [Managing Out-of-Memory Data (Dev.java)](https://dev.java/learn/api/io/) `EN`\
  Guia oficial. API de entrada e saída e tarefas comuns com arquivos.
- 📄 [Managing Dates and Regular Expressions (Dev.java)](https://dev.java/learn/api/date-time-regex/) `EN`\
  Guia oficial. API de data e hora e expressões regulares.

### 6. Reflection e anotações

- 🎥 [Simulando um Spring nosso: reflection e anotações](https://www.youtube.com/watch?v=5j5ypttqd3s) `PT`\
  Anotações próprias em um código que imita a injeção de dependências do Spring.
- 📄 [Reflection and Method Handles (Dev.java)](https://dev.java/learn/api/reflection-method-handles/) `EN`\
  Guia oficial. Como inspecionar e modificar objetos em tempo de execução.

### 7. Maven e Gradle

- 🎥 [Apache Maven: conceito, dependências e pom.xml](https://www.youtube.com/watch?v=6wtWu6C0tYQ) `PT`\
  O que é o Maven, como ele gerencia dependências e o papel do `pom.xml`.
- 🎥 [Gerenciamento de dependências e automação de build com Maven](https://www.youtube.com/watch?v=Ef1R9UZYZ4s) `PT`\
  Construção do projeto e criação do executável.
- 📄 [Introduction to the POM](https://maven.apache.org/guides/introduction/introduction-to-the-pom.html) `EN`\
  Leitura complementar. POM mínimo, Super POM, herança e agregação de módulos.
- 🎥 [Gradle Groovy, Gradle Kotlin ou Maven no Spring Boot: qual escolher?](https://www.youtube.com/watch?v=XJPIrNDu0cc) `PT`\
  Comparação curta das três opções ao criar um projeto.
- 📄 [Migrating Builds From Apache Maven (Gradle)](https://docs.gradle.org/current/userguide/migrating_from_maven.html) `EN`\
  Guia oficial. O Gradle explicado para quem já conhece Maven: ciclo de build, dependências e módulos.

### 8. API REST com Spring Boot

- 🎥 [Rest API do zero ao CRUD com Spring Boot](https://www.youtube.com/watch?v=eCriGGXSrbw) `PT`\
  Primeira API REST, reunindo Spring MVC, Spring Data JPA, Lombok e Postman.

### 9. Persistência com JPA e MongoDB

- 🎥 [Como criar um CRUD usando JPA com Hibernate e Spring Boot](https://www.youtube.com/watch?v=WGZZOUmU_VI) `PT`\
  Entidades, repositórios e as operações básicas em um projeto criado do zero.
- 📄 [Accessing Data with MongoDB](https://spring.io/guides/gs/accessing-data-mongodb/) `EN`\
  Guia oficial. Entidade, `MongoRepository` e consultas derivadas do nome do método.

### 10. Relacionamentos entre entidades

- 🎥 [Spring Data - Relacionamento One To Many](https://www.youtube.com/watch?v=VZ8re3nNTTA) `PT`\
  Criação de um relacionamento um para muitos com Spring Data JPA e conversão da lista com ModelMapper.
- 🎥 [Spring Data JPA - Many to Many (muitos para muitos)](https://www.youtube.com/watch?v=4Imjdl6spwY) `PT`\
  Implementação de um relacionamento muitos para muitos, com o código no GitHub.
- 📄 [Associations (A Short Guide to Hibernate 7)](https://docs.hibernate.org/orm/7.4/introduction/html_single/#associations) `EN`\
  Guia oficial. Lado dono da associação, `mappedBy` e por que só as mudanças no lado dono chegam ao banco.
- 📄 [The best way to map a @OneToMany relationship](https://vladmihalcea.com/the-best-way-to-map-a-onetomany-association-with-jpa-and-hibernate/) `EN`\
  Artigo do Vlad Mihalcea que compara o SQL gerado por `@OneToMany` unidirecional, com `@JoinColumn` e bidirecional.

### 11. Carregamento lazy e eager

- 🎥 [Inicializando atributos Lazy](https://www.youtube.com/watch?v=E-rmoyyYKvw) `PT`\
  O erro "could not initialize proxy - no Session", atributos lazy carregados sem querer e como tratar os dois casos.
- 📄 [Proxies and lazy fetching (A Short Guide to Hibernate 7)](https://docs.hibernate.org/orm/7.4/introduction/html_single/#proxies-and-lazy-fetching) `EN`\
  Guia oficial. Como funcionam os proxies e por que acessá-los após o fim da sessão lança `LazyInitializationException`.
- 📄 [Open EntityManager in View (Spring Boot)](https://docs.spring.io/spring-boot/reference/data/sql.html#data.sql.jpa-and-spring-data.open-entity-manager-in-view) `EN`\
  Referência oficial. O padrão que permite carregamento lazy na camada web, ativo por padrão, e como desligá-lo com `spring.jpa.open-in-view`.

### 12. Problema N+1

- 🎥 [O problema do n mais 1](https://www.youtube.com/watch?v=JFmyDZT_czs) `PT`\
  Por que uma consulta JPA pode gerar muitas outras e como resolver com `fetch`.
  > **Nota:** o vídeo é de 2014. O conceito continua válido, mas siga a documentação atual para configuração e imports.
- 🎥 [The N+1 Query Problem in Spring Data JPA](https://www.youtube.com/watch?v=NNYaknokxeI) `EN`\
  Vídeo curto e recente. Causa do problema, como percebê-lo no log de SQL e correção com `JOIN FETCH` e `@EntityGraph`.
- 📄 [N+1 query problem with JPA and Hibernate](https://vladmihalcea.com/n-plus-1-query-problem/) `EN`\
  Artigo do Vlad Mihalcea que reproduz o problema em SQL puro e com JPA, tanto com `FetchType.EAGER` quanto com `FetchType.LAZY`.

### 13. Estratégias de busca com JPA

- 🎥 [JOIN FETCH with Hibernate - The end of n+1 select issues](https://www.youtube.com/watch?v=QAaTLLYdHJ0) `EN`\
  Como indicar em cada consulta quais relacionamentos carregar com `JOIN FETCH`.
- 📄 [Association fetching (A Short Guide to Hibernate 7)](https://docs.hibernate.org/orm/7.4/introduction/html_single/#association-fetching) `EN`\
  Guia oficial. Compara busca em lote, por subselect e por join, e recomenda mapear como lazy e pedir o join onde for preciso.
- 📄 [Configuring Fetch- and LoadGraphs (Spring Data JPA)](https://docs.spring.io/spring-data/jpa/reference/jpa/query-methods.html#jpa.entity-graph) `EN`\
  Referência oficial. `@EntityGraph` nos métodos do repositório, com grafo nomeado ou `attributePaths`.
- 📄 [Spring Data JPA MultipleBagFetchException](https://vladmihalcea.com/spring-data-jpa-multiplebagfetchexception/) `EN`\
  Artigo do Vlad Mihalcea sobre o erro ao buscar duas listas de uma vez e a solução com duas consultas, sem produto cartesiano.

### 14. Transações com Spring

- 🎥 [Spring @Transactional: Why Your Database Isn't Actually Rolling Back](https://www.youtube.com/watch?v=T5DxXR4Puj8) `EN`\
  Armadilhas que impedem o rollback e corrompem dados.
- 🎥 [Spring @Transactional Propagation & Isolation Levels Explained](https://www.youtube.com/watch?v=E_Sb48BFoF0) `EN`\
  Quando um método entra em uma transação existente, cria outra ou roda sem nenhuma.
- 📄 [Using @Transactional (Spring Framework)](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) `EN`\
  Referência oficial. Configurações, regras de rollback e por que chamadas internas não passam pelo proxy.

### 15. Migrações com Flyway

- 🎥 [Criando migrations com Flyway no seu projeto Java Spring e PostgreSQL](https://www.youtube.com/watch?v=LX5jaieOIAk) `PT`\
  Criação e gerenciamento de migrations em um projeto Spring.
- 📄 [Database Initialization (Spring Boot)](https://docs.spring.io/spring-boot/how-to/data-initialization.html) `EN`\
  Leitura complementar. Nome e local dos scripts e por que não misturar Flyway com `schema.sql`.

### 16. Validação e tratamento de erros

- 🎥 [Como lidar com exceções do jeito certo no Spring Boot](https://www.youtube.com/watch?v=flACDehG04A) `PT`\
  Tratamento de erros centralizado com `@RestControllerAdvice`.
- 📄 [Validation (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-validation.html) `EN`\
  Validação com `@Valid` e as exceções que cada forma de uso lança.
- 📄 [Error Responses (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html) `EN`\
  Respostas de erro padronizadas com `ProblemDetail`.

### 17. Documentação com OpenAPI

- 🎥 [Documentando uma API no Spring Boot 3 com SpringDoc e Swagger](https://www.youtube.com/watch?v=rFG2-_Wj4x0) `PT`\
  Configuração do springdoc e documentação dos endpoints.
  > **Nota:** o material usa uma versão anterior do Spring Boot. Se o seu projeto usar a 4, confira os nomes dos starters.
- 📄 [springdoc-openapi FAQ](https://springdoc.org/faq) `EN`\
  Leitura complementar. Dúvidas comuns de configuração do springdoc.

### 18. Testes de integração

- 🎥 [Spring Boot Testcontainers: Integration Testing made easy!](https://www.youtube.com/watch?v=erp-7MCK5BU) `EN`\
  Testes de repositório e de controller com um PostgreSQL real em container.
- 📄 [Testcontainers (Spring Boot)](https://docs.spring.io/spring-boot/reference/testing/testcontainers.html) `EN`\
  Referência oficial. Containers como beans, extensão do JUnit e service connections.
- 📄 [Repository integration tests with Hibernate Statistics](https://www.codecentric.de/en/knowledge-hub/blog/count-your-queries-repository-integration-tests-hibernate-statistics) `EN`\
  Artigo da codecentric que conta as consultas nos testes de repositório para evitar que o N+1 volte.

### 19. API REST com Quarkus

- 🎥 [Java moderno com Quarkus: sua primeira API REST em minutos](https://www.youtube.com/watch?v=-spGTE-jyJo) `PT`\
  Criação de uma API e teste dos endpoints no Postman.
- 🎥 [Quarkus Panache: o bom e velho CRUD e repos](https://www.youtube.com/watch?v=d7ZDHu-qzGI) `PT`\
  CRUD com active record, depois refatorado para repository.
- 📄 [Creating your first application (Quarkus)](https://quarkus.io/guides/getting-started/) `EN`\
  Guia oficial. Endpoint, live coding, injeção e testes.
- 📄 [Simplified Hibernate ORM with Panache (Quarkus)](https://quarkus.io/guides/hibernate-orm-panache/) `EN`\
  Guia oficial. Os padrões active record e repository com Panache.

### 20. Quarkus nativo, resiliente e testado

- 🎥 [Build Native Java Apps with Micronaut, Quarkus, and Spring Boot](https://www.youtube.com/watch?v=sTebxMbPTCQ) `EN`\
  APIs seguras compiladas como imagens nativas em três frameworks.
  > **Nota:** é de 2022. Siga o guia oficial para as versões atuais.
- 📄 [Building a native executable (Quarkus)](https://quarkus.io/guides/building-native-image/) `EN`\
  Guia oficial. Quando vale a pena, configuração da GraalVM, teste e container.
- 📄 [SmallRye Fault Tolerance (Quarkus)](https://quarkus.io/guides/smallrye-fault-tolerance/) `EN`\
  Guia oficial. Retry, timeout, fallback, circuit breaker e rate limit.
- 📄 [Testing your application (Quarkus)](https://quarkus.io/guides/getting-started-testing/) `EN`\
  Guia oficial. Testes de endpoint com REST Assured e injeção nos testes.

### 21. Interfaces gráficas com JavaFX

- 📄 [Getting Started with JavaFX](https://openjfx.io/openjfx-docs/) `EN`\
  Guia oficial para criar e executar um projeto JavaFX, inclusive com Maven.
- 🎥 [Convertendo o projeto para Maven: Show do Milhão em JavaFX](https://www.youtube.com/watch?v=tOKZDOVt8o8) `PT`\
  Aula curta que converte um projeto JavaFX para Maven.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `bank-account-simulator` | Contas corrente e poupança no terminal, com herança, polimorfismo, exceções próprias e testes. | 1 e 3 |
| `csv-report-cli` | Ferramenta de linha de comando que resume um CSV de gastos, empacotada com Maven em um JAR executável. | 1 a 5 e 7 |
| `mini-di-container` | Container de injeção de dependências com anotações próprias, escopos, detecção de ciclos e mensagens de erro claras. | 1 a 3 e 6 |
| `kanban-desktop` | Quadro de tarefas em JavaFX com arrastar e soltar e dados salvos em arquivo. | 1, 5, 7 e 21 |
| `url-shortener` | Encurtador de links com validação da URL, expiração e contagem de acessos. | 8, 9 e 16 |
| `course-enrollment-api` | Matrícula de alunos em turmas, com nota e data guardadas na entidade de ligação, controle de vagas e remoção que não deixa registros órfãos. | 8 a 10 |
| `recipe-catalog` | Catálogo de receitas em MongoDB com busca por ingredientes, paginação e contrato OpenAPI com exemplos. | 8, 9, 16 e 17 |
| `personal-finance-desktop` | Controle financeiro em JavaFX com gráficos, filtros e projeto Maven dividido em módulos de domínio e interface. | 1, 7 e 21 |
| `n-plus-one-lab` | Blog com milhares de posts, comentários e tags em que a mesma listagem existe com N+1, `JOIN FETCH`, `@EntityGraph` e busca em lote, com um relatório do número de consultas e do tempo de cada versão. | 9 a 13 |
| `legacy-schema-migration` | Banco já populado que muda de estrutura em várias migrações Flyway, sem perder dados, com testes que verificam cada etapa. | 9, 15 e 18 |
| `clinic-scheduler` | Agenda de consultas que impede horários em conflito mesmo com requisições simultâneas, com erros padronizados e testes em PostgreSQL real. | 8 a 10 e 14 a 18 |
| `parcel-tracking-quarkus` | Rastreamento de encomendas em Quarkus que consulta uma transportadora instável, com fallback, testes e um comparativo de inicialização e memória entre JVM e executável nativo. | 19 e 20 |
| `music-streaming-catalog` | Catálogo de artistas, álbuns, faixas e playlists com listagens paginadas, `open-in-view` desligado e um limite de consultas por endpoint verificado nos testes. | 8 a 18 |

---

## Bancos de dados

Materiais de estudo sobre modelagem relacional, transações, índices, bancos NoSQL, busca textual e distribuição de dados.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 4 cobrem os fundamentos; os itens 5 a 10, a implementação. Os itens 5 a 9 são independentes entre si. Para usar esses bancos com JPA e Spring, veja a [trilha de Java](#java).

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Modelagem relacional e normalização](#1-modelagem-relacional-e-normalização) | Fundamentos |
| 2 | [Transações e níveis de isolamento](#2-transações-e-níveis-de-isolamento) | Fundamentos |
| 3 | [Índices e planos de execução](#3-índices-e-planos-de-execução) | Fundamentos |
| 4 | [Tipos de bancos NoSQL](#4-tipos-de-bancos-nosql) | Fundamentos |
| 5 | [Redis](#5-redis) | Implementação |
| 6 | [Sharding com MongoDB](#6-sharding-com-mongodb) | Implementação |
| 7 | [Cassandra](#7-cassandra) | Implementação |
| 8 | [Neo4j](#8-neo4j) | Implementação |
| 9 | [Busca textual com Elasticsearch](#9-busca-textual-com-elasticsearch) | Implementação |
| 10 | [Replicação e particionamento](#10-replicação-e-particionamento) | Implementação |

### 1. Modelagem relacional e normalização

- 🎥 [Normalização de dados em bancos de dados (1FN, 2FN, 3FN)](https://www.youtube.com/watch?v=TOFZQ5wm1UI) `PT`\
  As três principais formas normais, com relações problemáticas corrigidas passo a passo.
- 🎥 [Normalização de bancos de dados (resumo completo)](https://www.youtube.com/watch?v=E6vqUyDQBME) `PT`\
  Aula mais longa sobre as regras que evitam redundâncias e anomalias.

### 2. Transações e níveis de isolamento

- 🎥 [Inconsistência de banco de dados](https://www.youtube.com/watch?v=8aGOxYq5eqk) `PT`\
  Os quatro níveis de isolamento e sua relação com ACID, com código no GitHub.
- 📄 [Transaction Isolation (PostgreSQL)](https://www.postgresql.org/docs/current/transaction-iso.html) `EN`\
  Documentação oficial. O que cada nível permite e quando a aplicação precisa repetir a transação.

### 3. Índices e planos de execução

- 🎥 [EXPLAIN ANALYZE no Postgres: uma query fica 1.000x mais lenta?](https://www.youtube.com/watch?v=qiiuVds2ahc) `PT`\
  Corte curto que compara full table scan, index scan, bitmap heap scan e índices de trigramas.
- 📄 [Using EXPLAIN (PostgreSQL)](https://www.postgresql.org/docs/current/using-explain.html) `EN`\
  Documentação oficial. Como ler um plano e comparar a estimativa com a execução real.
- 📄 [Index Types (PostgreSQL)](https://www.postgresql.org/docs/current/indexes-types.html) `EN`\
  Documentação oficial. B-tree, hash, GiST, SP-GiST, GIN e BRIN.
- 📄 [Use The Index, Luke](https://use-the-index-luke.com/) `EN`\
  Livro online e gratuito do Markus Winand sobre índices para desenvolvedores, em vários bancos.

### 4. Tipos de bancos NoSQL

- 🎥 [NoSQL Databases Explained](https://www.youtube.com/watch?v=aCeV6z9MWes) `EN`\
  Compara na prática bancos de chave-valor, documentos, colunas largas e grafos.
- 📄 [Modelagem de dados no MongoDB](https://www.mongodb.com/pt-br/docs/manual/data-modeling/) `PT`\
  Documentação oficial. Diferenças de projeto de esquema entre bancos relacionais e de documentos.

### 5. Redis

- 🎥 [Aprenda a usar cache nos seus projetos Spring Boot](https://www.youtube.com/watch?v=YcI9b-lgi7w) `PT`\
  Da motivação do cache ao uso do Redis em um projeto Spring Boot.
- 📄 [Redis data types](https://redis.io/docs/latest/develop/data-types/) `EN`\
  Documentação oficial. Strings, hashes, listas, conjuntos, streams e demais tipos.
- 📄 [Key eviction (Redis)](https://redis.io/docs/latest/develop/reference/eviction/) `EN`\
  Documentação oficial. O que acontece quando a memória acaba e como escolher a política.

### 6. Sharding com MongoDB

- 📄 [Introdução e arquitetura de sharding (MongoDB)](https://www.mongodb.com/pt-br/docs/manual/sharding/) `PT`\
  Documentação oficial. Chave de fragmentação, estratégias por hash e por intervalo e balanceamento.

### 7. Cassandra

- 🎥 [Partitioning Key vs Clustering Keys in Cassandra](https://www.youtube.com/watch?v=S9rmf4X7E_E) `EN`\
  Como a escolha das chaves afeta o desempenho das consultas.
- 📄 [Data modeling: Introduction (Apache Cassandra)](https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/intro.html) `EN`\
  Documentação oficial. Modelagem guiada pelas consultas, partições e comparação com o modelo relacional.

### 8. Neo4j

- 🎥 [Neo4j Cypher Basics: Reading & Writing Data](https://www.youtube.com/watch?v=TfojDtTfzcc) `EN`\
  Vídeo oficial e curto com `MATCH` e `MERGE` em uma base de filmes.
- 📄 [What is graph data modeling? (Neo4j)](https://neo4j.com/docs/getting-started/data-modeling/) `EN`\
  Guia oficial sobre como modelar um domínio em nós e relacionamentos.
- 📄 [What is Cypher? (Neo4j)](https://neo4j.com/docs/getting-started/cypher/) `EN`\
  Guia oficial da sintaxe de nós, relacionamentos, propriedades e padrões.

### 9. Busca textual com Elasticsearch

- 🎥 [Elasticsearch: entendendo o ecossistema e o inverted index](https://www.youtube.com/watch?v=TMxO2cNeOe8) `PT`\
  Funcionamento interno do Elasticsearch e do índice invertido.
  > **Nota:** é de 2016. Use-o só para o conceito e siga a documentação atual para comandos e configuração.
- 📄 [How full-text search works (Elastic)](https://www.elastic.co/docs/solutions/search/full-text/how-full-text-works) `EN`\
  Documentação oficial. Análise do texto, índice invertido e pontuação de relevância.
- 📄 [Get started with Query DSL (Elastic)](https://www.elastic.co/docs/reference/query-languages/query-dsl/full-text-filter-tutorial) `EN`\
  Tutorial oficial com busca em vários campos, filtros e critérios combinados.

### 10. Replicação e particionamento

- 🎥 [Database Replication vs Sharding](https://www.youtube.com/watch?v=extS4UqJWOM) `EN`\
  Replicação síncrona e assíncrona, atraso, failover e os custos do sharding.
- 📄 [High Availability, Load Balancing, and Replication (PostgreSQL)](https://www.postgresql.org/docs/current/high-availability.html) `EN`\
  Documentação oficial. Compara soluções e detalha standby, streaming replication e failover.
- 📄 [Table Partitioning (PostgreSQL)](https://www.postgresql.org/docs/current/ddl-partitioning.html) `EN`\
  Documentação oficial. Particionamento declarativo, partition pruning e boas práticas.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `spreadsheet-normalizer` | Uma planilha real e bagunçada de vendas transformada em um esquema na 3FN, com script de carga e consultas que provam que nada se perdeu. | 1 |
| `isolation-anomalies-lab` | Testes que provocam leitura não repetível, atualização perdida e write skew, e mostram qual nível de isolamento evita cada uma. | 2 |
| `slow-query-clinic` | Banco com milhões de linhas e dez consultas lentas, cada uma com plano antes e depois, índice criado e custo na escrita. | 3 |
| `who-knows-whom` | Recomendação de conexões em Neo4j e em SQL recursivo, comparando código e tempo conforme a profundidade aumenta. | 3, 4 e 8 |
| `polyglot-job-board` | Portal de vagas com PostgreSQL como fonte da verdade, busca no Elasticsearch, cache no Redis e histórico de visualizações no Cassandra, com reconstrução dos dados derivados. | 1 a 5, 7 e 9 |
| `replica-lag-demo` | PostgreSQL com réplica de leitura e tabela particionada por data, mostrando o atraso da réplica, a leitura das próprias escritas e um failover manual. | 2, 3 e 10 |

---

## Testes e qualidade de software

Materiais de estudo sobre testes automatizados e qualidade de código em Java, do TDD aos testes de carga e benchmarks.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 4 cobrem os fundamentos; os itens 5 a 8, a implementação. Os testes de integração com Testcontainers estão na [trilha de Java](#java) e os testes de arquitetura com ArchUnit, na de [arquitetura de software](#arquitetura-de-software).

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Estratégia de testes](#1-estratégia-de-testes) | Fundamentos |
| 2 | [Test-Driven Development](#2-test-driven-development) | Fundamentos |
| 3 | [JUnit, AssertJ e testes parametrizados](#3-junit-assertj-e-testes-parametrizados) | Fundamentos |
| 4 | [Mocks e stubs](#4-mocks-e-stubs) | Fundamentos |
| 5 | [Análise estática e quality gate](#5-análise-estática-e-quality-gate) | Implementação |
| 6 | [Testes de mutação](#6-testes-de-mutação) | Implementação |
| 7 | [Testes de carga com k6](#7-testes-de-carga-com-k6) | Implementação |
| 8 | [Benchmarks com JMH](#8-benchmarks-com-jmh) | Implementação |

### 1. Estratégia de testes

- 📄 [The Practical Test Pyramid (Martin Fowler)](https://martinfowler.com/articles/practical-test-pyramid.html) `EN`\
  Os níveis da pirâmide aplicados a uma aplicação de exemplo e o que testar em cada um.

### 2. Test-Driven Development

- 🎥 [TDD com JUnit 5: regras de negócio de um sistema bancário](https://www.youtube.com/watch?v=isOY-qG5bxU) `PT`\
  Regras implementadas a partir dos testes, com um projeto inicial disponível.
- 🎥 [Testes unitários com TDD na prática, com um exemplo simples](https://www.youtube.com/watch?v=xEY7T_IgE9I) `PT`\
  Test first, baby steps e o ciclo red, green, refactor.
  > **Nota:** o exemplo é em C#, mas o ciclo é o mesmo em Java.
- 📄 [Test Driven Development (Martin Fowler)](https://martinfowler.com/bliki/TestDrivenDevelopment.html) `EN`\
  Definição curta do ciclo e de seus benefícios.

### 3. JUnit, AssertJ e testes parametrizados

- 🎥 [Testes unitários no Java com JUnit e Mockito](https://www.youtube.com/watch?v=4oQvR_sUlDc) `PT`\
  Live longa que escreve testes unitários em Java.
- 📄 [Parameterized Classes and Tests (JUnit)](https://docs.junit.org/current/writing-tests/parameterized-classes-and-tests.html) `EN`\
  Guia oficial. Um mesmo teste com vários dados, vindos de valores, enums, métodos ou CSV.
- 📄 [AssertJ Core: Quick start](https://docs.assertj.dev/assertj-core/3.27/quickstart/) `EN`\
  Guia oficial de instalação e uso das asserções fluentes.

### 4. Mocks e stubs

- 🎥 [Começando com testes unitários no Java Spring](https://www.youtube.com/watch?v=T6ChO8LQxRE) `PT`\
  Mocks com Mockito e banco H2 nos testes de uma aplicação Spring.
- 📄 [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html) `EN`\
  Verificação de estado e de comportamento e os custos de acoplar testes à implementação.
- 📄 [Mockito](https://site.mockito.org/) `EN`\
  Site oficial, com exemplos de verificação e stubbing e links para a documentação.

### 5. Análise estática e quality gate

- 🎥 [Code Coverage Testing using JaCoCo and SonarQube](https://www.youtube.com/watch?v=IFAoB5nrf5A) `EN`\
  Integração do JaCoCo com Maven e envio do relatório ao SonarQube.
- 📄 [Understanding quality gates (SonarQube)](https://docs.sonarsource.com/sonarqube-community-build/quality-standards-administration/managing-quality-gates/introduction-to-quality-gates) `EN`\
  Documentação oficial. Condições, o gate recomendado e o foco em código novo.
- 📄 [SpotBugs manual](https://spotbugs.readthedocs.io/en/stable/) `EN`\
  Manual oficial da ferramenta que procura padrões de bugs em Java.

### 6. Testes de mutação

- 🎥 [Mutation Testing Tutorial with PITest in Java](https://www.youtube.com/watch?v=50wS6U2IWEw) `EN`\
  Introdução curta ao PIT, que altera o código para ver se os testes percebem.
- 📄 [Maven Quick Start (PIT)](https://pitest.org/quickstart/maven/) `EN`\
  Guia oficial de configuração do plugin e de suas opções.

### 7. Testes de carga com k6

- 🎥 [Teste de stress com k6 e Grafana](https://www.youtube.com/watch?v=8I9csmp82qI) `PT`\
  Instalação, teste de uma API REST e leitura dos resultados no Grafana.
- 📄 [API load testing (Grafana k6)](https://grafana.com/docs/k6/latest/testing-guides/api-load-testing/) `EN`\
  Guia oficial. Como modelar a carga e verificar funcionalidade e metas.
- 📄 [Thresholds (Grafana k6)](https://grafana.com/docs/k6/latest/using-k6/thresholds/) `EN`\
  Documentação oficial. Critérios que fazem o teste passar ou falhar.

### 8. Benchmarks com JMH

- 📄 [Java Microbenchmark Harness (JMH)](https://github.com/openjdk/jmh) `EN`\
  Repositório oficial, com o modo de uso recomendado e exemplos.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `tax-calculator-kata` | Calculadora de imposto progressivo feita com TDD, um commit por passo do ciclo, com as faixas cobertas por testes parametrizados. | 2 e 3 |
| `untestable-code-rescue` | Classe legada com data atual, HTTP e banco embutidos, coberta por testes de caracterização e depois separada em partes testáveis. | 1, 3 e 4 |
| `mutation-score-gate` | Biblioteca com 100% de cobertura e testes fracos, melhorada até atingir uma meta de mutantes mortos exigida no build. | 3, 5 e 6 |
| `json-parser-bench` | Benchmark de três bibliotecas de JSON em vários tamanhos de documento, com análise dos erros comuns de medição. | 8 |
| `quality-pipeline` | API de reservas de salas cujo build falha por teste, bug estático, quality gate, mutação ou latência acima do limite no k6. | 1 a 7 |

---

## Concorrência em Java

Materiais de estudo sobre threads, sincronização, execução assíncrona, virtual threads e programação reativa em Java.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 3 cobrem os fundamentos; os itens 4 a 6, a implementação. Antes, estude coleções e lambdas na [trilha de Java](#java).

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Threads e sincronização](#1-threads-e-sincronização) | Fundamentos |
| 2 | [Locks e sincronizadores](#2-locks-e-sincronizadores) | Fundamentos |
| 3 | [Executors e Fork/Join](#3-executors-e-forkjoin) | Fundamentos |
| 4 | [CompletableFuture](#4-completablefuture) | Implementação |
| 5 | [Virtual threads](#5-virtual-threads) | Implementação |
| 6 | [Programação reativa com WebFlux](#6-programação-reativa-com-webflux) | Implementação |

### 1. Threads e sincronização

- 🎥 [Lide com concorrência em Java: como sincronizar o acesso a recursos](https://www.youtube.com/watch?v=HQh0Omi7k7s) `PT`\
  O que acontece quando várias threads usam o mesmo recurso e uma forma de resolver.
- 📄 [Lesson: Concurrency (The Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/) `EN`\
  Tutorial oficial. Threads, interferência, sincronização, deadlock e objetos imutáveis.
  > **Nota:** foi escrito para o JDK 8 e não cobre recursos posteriores, como virtual threads.

### 2. Locks e sincronizadores

- 🎥 [Pare de usar synchronized em suas threads: use classes de locks](https://www.youtube.com/watch?v=GSMIMn16IC8) `PT`\
  Uso de `ReentrantLock` e `ReentrantReadWriteLock`.
- 🎥 [Synchronizers: CountDownLatch, CyclicBarrier, Semaphore](https://www.youtube.com/watch?v=Slb8uP7rY8U) `EN`\
  Vídeo curto sobre três sincronizadores, com código no GitHub.
- 📄 [java.util.concurrent (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) `EN`\
  Documentação oficial. Executors, filas, sincronizadores, coleções concorrentes e garantias de memória.

### 3. Executors e Fork/Join

- 🎥 [The 7 Constructor Parameters of ThreadPoolExecutor Explained](https://www.youtube.com/watch?v=w5w3qluc9yo) `EN`\
  O que há por trás de `newFixedThreadPool()` e como configurar o próprio pool.
- 🎥 [The Java Fork-Join Pool: Structure and Functionality](https://www.youtube.com/watch?v=NRfR69XlXJY) `EN`\
  Estrutura do framework, com `ForkJoinPool` e `ForkJoinTask`.
- 📄 [High Level Concurrency Objects (The Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/highlevel.html) `EN`\
  Tutorial oficial. Locks, executors, pools, fork/join, coleções concorrentes e variáveis atômicas.
  > **Nota:** também foi escrito para o JDK 8.

### 4. CompletableFuture

- 🎥 [Java 8 CompletableFuture: introdução à programação assíncrona](https://www.youtube.com/watch?v=ZiuBfpI-z10) `PT`\
  Primeira aula do DevDojo sobre o tema.
- 🎥 [CompletableFuture vs Future in Java](https://www.youtube.com/watch?v=boc27TUgZiw) `EN`\
  Encadear, combinar e recuperar tarefas, com código ao vivo.
- 📄 [CompletableFuture (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html) `EN`\
  Documentação oficial da classe e de seus métodos.

### 5. Virtual threads

- 🎥 [Virtual Threads in Java 21: Hands-On Tutorial](https://www.youtube.com/watch?v=B6ecR9Kr3Ic) `EN`\
  Funcionamento interno, comparação com platform threads e monitoramento.
- 📄 [Virtual Threads (Dev.java)](https://dev.java/learn/api/virtual-threads/) `EN`\
  Guia oficial. Criação, resultados, limite de taxa e pinning.
- 📄 [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491) `EN`\
  Por que `synchronized` prendia a virtual thread e o que mudou.

### 6. Programação reativa com WebFlux

- 🎥 [Spring WebFlux](https://www.youtube.com/watch?v=jW1YdAb3GZo) `PT`\
  Introdução curta ao módulo.
  > **Nota:** é de 2018. Use-o só para o conceito.
- 🎥 [Spring Boot WebFlux: Mono & Flux Internal Workflow](https://www.youtube.com/watch?v=ckfqcfzCg3w) `EN`\
  Criação do projeto e o fluxo interno de `Mono` e `Flux`.
- 📄 [WebFlux: Overview (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webflux/new-framework.html) `EN`\
  Referência oficial. O que é reativo, modelo de threads e quando escolher WebFlux ou MVC.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `dining-philosophers` | O jantar dos filósofos com deadlock reproduzível e três soluções, com contagem de refeições para mostrar se alguém passa fome. | 1 e 2 |
| `parallel-word-count` | Contagem de palavras em gigabytes de texto com uma thread, com pool fixo e com fork/join, comparando tempo e uso de CPU. | 1 e 3 |
| `mini-thread-pool` | Pool de threads próprio com fila limitada, política de rejeição e encerramento ordenado, testado sob concorrência. | 1 a 3 |
| `trip-price-aggregator` | Busca de preços em vários fornecedores lentos e instáveis, com prazo total, respostas parciais e cancelamento do que sobrou. | 3 e 4 |
| `ten-thousand-connections` | A mesma API que chama um serviço lento em três versões (pool de threads, virtual threads e WebFlux), comparadas em vazão, latência e memória sob carga. | 1 a 6 |

---

## Desenvolvimento web

Materiais de estudo sobre desenvolvimento web, do JavaScript puro ao React e ao Next.js com Supabase.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 3 cobrem os fundamentos; os itens 4 a 6, a implementação. Para usar React com um backend em Java, os itens 1 a 4 bastam.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [JavaScript no navegador](#1-javascript-no-navegador) | Fundamentos |
| 2 | [TypeScript](#2-typescript) | Fundamentos |
| 3 | [React](#3-react) | Fundamentos |
| 4 | [Estado global e deploy com React](#4-estado-global-e-deploy-com-react) | Implementação |
| 5 | [Next.js](#5-nextjs) | Implementação |
| 6 | [Supabase](#6-supabase) | Implementação |

### 1. JavaScript no navegador

- 🎥 [Como criar o jogo da cobrinha com JavaScript e HTML](https://www.youtube.com/watch?v=LyWSsZktVOg) `PT`\
  Configuração do canvas e lógica do jogo, passo a passo.
- 📄 [Usando a API Web Storage](https://developer.mozilla.org/pt-BR/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API) `PT`\
  Como guardar dados no `localStorage` e verificar se ele está disponível.

### 2. TypeScript

- 🎥 [Introdução ao TypeScript para iniciantes](https://www.youtube.com/watch?v=HMjXHypKF0o) `PT`\
  Instalação, `tsconfig.json` e primeiros tipos.
- 📄 [TypeScript para programadores JavaScript](https://www.typescriptlang.org/pt/docs/handbook/typescript-in-5-minutes.html) `PT`\
  Inferência, composição de tipos e tipagem estrutural.

### 3. React

- 🎥 [React do zero com Vite: primeiro projeto e componentes](https://www.youtube.com/watch?v=G8VkRGXXdus) `PT`\
  Live que cria um projeto com Vite e monta componentes simples.
- 🎥 [useState e useEffect](https://www.youtube.com/watch?v=ccWlPKwMqIY) `PT`\
  Aula curta que cria um componente com os dois hooks.
  > **Nota:** é de 2022. Os hooks continuam iguais, mas crie o projeto com Vite.
- 📄 [Início rápido (React)](https://pt-br.react.dev/learn) `PT`\
  Documentação oficial. Componentes, JSX, eventos, estado e hooks.
- 📄 [Synchronizing with Effects (React)](https://pt-br.react.dev/learn/synchronizing-with-effects) `PT`\
  Documentação oficial. Como escrever um efeito e quando ele não é necessário.

### 4. Estado global e deploy com React

- 🎥 [React Context API for State Management](https://www.youtube.com/watch?v=8T41V45LBhY) `EN`\
  Palestra que apresenta o Context e o compara com o Redux.
- 📄 [Passando dados profundamente com contexto (React)](https://pt-br.react.dev/learn/passing-data-deeply-with-context) `PT`\
  Documentação oficial. O problema de passar props e o que tentar antes de usar contexto.
- 📄 [Redux Quick Start](https://redux.js.org/tutorials/quick-start) `EN`\
  Tutorial oficial com Redux Toolkit e React.
- 📄 [Deploying a Static Site (Vite)](https://vite.dev/guide/static-deploy) `EN`\
  Guia oficial de build e publicação em Netlify, Vercel, GitHub Pages e outros.

### 5. Next.js

- 📄 [Next.js Learn: App Router](https://nextjs.org/learn/dashboard-app) `EN`\
  Curso oficial que constrói um dashboard completo.
  > **Nota:** pressupõe conhecimento básico de React, visto no item 3.
- 📄 [Server Actions and Mutations](https://nextjs.org/docs/app/guides/server-actions) `EN`\
  Funcionamento, segurança e atualização de cache das Server Actions.

### 6. Supabase

- 📄 [Build a Next.js user management app](https://supabase.com/docs/guides/getting-started/tutorials/with-nextjs) `EN`\
  Tutorial oficial com sessão em cookies, cadastro, login e página de conta.
- 📄 [Auth (Supabase)](https://supabase.com/docs/guides/auth) `EN`\
  Visão geral da autenticação e dos métodos de login.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `markdown-notes` | Bloco de notas com visualização de Markdown ao vivo, busca e dados no `localStorage`, sem framework. | 1 |
| `typed-form-kit` | Biblioteca pequena de validação de formulários em TypeScript, em que o tipo dos dados é inferido das regras. | 1 e 2 |
| `helpdesk-spa` | Interface em React de uma central de chamados que consome uma API Java, com formulários validados, sessão em contexto, estados de carregamento e erro e deploy na Vercel ou no Netlify. | 1 a 4 |
| `dev-blog` | Blog em Next.js com páginas estáticas, rotas dinâmicas, busca e metadados para SEO. | 2, 3 e 5 |
| `shared-expenses` | Divisão de despesas entre grupos em Next.js e Supabase, com convites, atualização em tempo real e acesso restrito aos membros por row level security. | 1 a 3, 5 e 6 |

---

## Arquitetura de software

Materiais de estudo sobre princípios e padrões de projeto, estilos de arquitetura, modelagem de domínio e organização do código, com exemplos em Java e Spring Boot.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 6 cobrem os fundamentos; os itens 7 a 10, a implementação. Os itens 1 e 2 tratam do design do código; os demais, da arquitetura do sistema. Para se aprofundar, siga depois para as trilhas de [microsserviços](#microsserviços) e [system design](#system-design).

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [SOLID e refatoração](#1-solid-e-refatoração) | Fundamentos |
| 2 | [Padrões de projeto](#2-padrões-de-projeto) | Fundamentos |
| 3 | [Estilos de arquitetura](#3-estilos-de-arquitetura) | Fundamentos |
| 4 | [Decisões e diagramas](#4-decisões-e-diagramas) | Fundamentos |
| 5 | [Domain-Driven Design](#5-domain-driven-design) | Fundamentos |
| 6 | [Arquitetura hexagonal e limpa](#6-arquitetura-hexagonal-e-limpa) | Fundamentos |
| 7 | [Arquitetura hexagonal com Spring Boot](#7-arquitetura-hexagonal-com-spring-boot) | Implementação |
| 8 | [Monólito modular](#8-monólito-modular) | Implementação |
| 9 | [Eventos e CQRS](#9-eventos-e-cqrs) | Implementação |
| 10 | [Testes de arquitetura com ArchUnit](#10-testes-de-arquitetura-com-archunit) | Implementação |

### 1. SOLID e refatoração

- 🎥 [SOLID: nunca foi tão fácil aprender SOLID e arquitetura limpa](https://www.youtube.com/watch?v=oyKVLCO1wJ0) `PT`\
  Explicação dos cinco princípios e de como eles melhoram o código.
- 🎥 [Refatoração: code smells e testes](https://www.youtube.com/watch?v=YC_k460-8fI) `PT`\
  Live de leitura do livro de refatoração, sobre code smells e a importância dos testes.
- 📄 [Refactoring (Refactoring.Guru)](https://refactoring.guru/pt-br/refactoring) `EN`\
  Guia do Refactoring.Guru sobre código limpo, code smells e técnicas de refatoração.
- 📄 [Catalog of Refactorings (Martin Fowler)](https://refactoring.com/catalog/) `EN`\
  Catálogo online das refatorações do livro, para consulta.

### 2. Padrões de projeto

- 🎥 [Java: padrões de projeto (design patterns)](https://www.youtube.com/watch?v=eQ2ssnf751c) `PT`\
  Aula longa com Factory Method, Abstract Factory, Composite, Adapter, State e Observer.
- 🎥 [O padrão de projeto Strategy](https://www.youtube.com/watch?v=CHW17vSBLPY) `PT`\
  Vídeo curto sobre como trocar o comportamento de um objeto em tempo de execução.
- 📄 [Padrões de projeto (Refactoring.Guru)](https://refactoring.guru/pt-br/design-patterns) `PT`\
  Catálogo do Refactoring.Guru, com classificação, benefícios e críticas.
- 📄 [Padrões de projeto em Java (Refactoring.Guru)](https://refactoring.guru/pt-br/design-patterns/java) `PT`\
  Exemplos de código comentados de cada padrão.

### 3. Estilos de arquitetura

- 📄 [Estilos de arquitetura (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/guide/architecture-styles/) `PT`\
  Compara N camadas, microsserviços, eventos e outros estilos, com benefícios e desafios.
- 📄 [Software Architecture Guide (Martin Fowler)](https://martinfowler.com/architecture/) `EN`\
  Leitura complementar. O que é arquitetura, por que ela importa e índice de artigos sobre o tema.

### 4. Decisões e diagramas

- 📄 [Processo de ADR (AWS)](https://docs.aws.amazon.com/pt_br/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) `PT`\
  O que registrar em uma decisão de arquitetura e como adotar e revisar cada registro.
- 📄 [The C4 model for visualising software architecture](https://c4model.com/) `EN`\
  Site oficial do modelo C4, que descreve a arquitetura em níveis: contexto, containers, componentes e código.

### 5. Domain-Driven Design

- 🎥 [DDD: o que é e como utilizar o Domain-Driven Design](https://www.youtube.com/watch?v=Lw3bDBVjZMo) `PT`\
  Introdução curta aos objetivos do DDD e à modelagem estratégica e tática.
- 📄 [Bounded Context (Martin Fowler)](https://martinfowler.com/bliki/BoundedContext.html) `EN`\
  Por que dividir um domínio grande em contextos com modelos próprios.

### 6. Arquitetura hexagonal e limpa

- 🎥 [Arquitetura Hexagonal na Prática: arquitetura com Java e Spring Boot](https://www.youtube.com/watch?v=UKSj5VJEzps) `PT`\
  Regra de negócio no núcleo e interações externas em adaptadores.
- 📄 [Uma breve introdução à arquitetura limpa](https://www.freecodecamp.org/portuguese/news/uma-breve-introducao-a-arquitetura-limpa/) `PT`\
  Conceito em tópicos, representações visuais e código de exemplo.
- 🎥 [Clean architecture: Provavelmente você não quer isso](https://www.youtube.com/watch?v=SQfpiDlYd0g) `PT`\
  Contraponto. O custo de desacoplar tudo pensando em trocas de tecnologia que talvez não aconteçam.

### 7. Arquitetura hexagonal com Spring Boot

- 🎥 [Arquitetura hexagonal na prática com Spring Boot](https://www.youtube.com/watch?v=1PMCPgRIqNE) `PT`\
  Análise da implementação de um microsserviço com portas e adaptadores.
- 📄 [Repositório arquitetura-hexagonal](https://github.com/monicaribeiro/arquitetura-hexagonal) `EN`\
  Projeto de exemplo para comparar a organização dos pacotes.

### 8. Monólito modular

- 🎥 [Monólito x microsserviços? O custo real de separar](https://www.youtube.com/watch?v=jdmN2ASi31k) `PT`\
  Compara monólito, monólito modular e microsserviços, com medições e casos reais.
- 📄 [Fundamentals (Spring Modulith)](https://docs.spring.io/spring-modulith/reference/fundamentals.html) `EN`\
  Referência oficial. Como definir módulos, suas APIs e as dependências permitidas em uma aplicação Spring Boot.

### 9. Eventos e CQRS

- 🎥 [Arquitetura Orientada a Eventos: o guia completo](https://www.youtube.com/watch?v=8xFBQc1A4B8) `PT`\
  Serviços que reagem a eventos de forma independente, com um exemplo de pedidos.
- 📄 [Padrão CQRS (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/patterns/cqrs) `PT`\
  Separação dos modelos de leitura e gravação, quando usar e como combinar com event sourcing.
- 📄 [What do you mean by “Event-Driven”? (Martin Fowler)](https://martinfowler.com/articles/201701-event-driven.html) `EN`\
  Leitura complementar. Diferencia notificação, transferência de estado por eventos, event sourcing e CQRS.

### 10. Testes de arquitetura com ArchUnit

- 🎥 [Documentando e testando sua arquitetura Java com ArchUnit](https://www.youtube.com/watch?v=KWN6LbLg6LQ) `PT`\
  Palestra sobre testes que documentam e protegem a arquitetura.
- 📄 [ArchUnit User Guide](https://www.archunit.org/userguide/html/000_Index.html) `EN`\
  Referência oficial. O que verificar e como escrever as regras.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `shipping-rules-refactor` | Cálculo de frete em um único método cheio de condicionais, refatorado em passos pequenos para Strategy, Factory e Decorator, com testes que passam a cada commit. | 1 e 2 |
| `architecture-katas` | Três sistemas fictícios descritos com diagramas C4 e ADRs que comparam pelo menos dois estilos para cada um, sem escrever código. | 3 e 4 |
| `parking-lot-core` | Domínio de um estacionamento, com vagas, tarifas e tempo de permanência, usado por linha de comando e testado sem framework. | 5 e 6 |
| `swappable-notifier` | Serviço de notificações com uma porta de saída e adaptadores de email, webhook e memória, trocados por configuração. | 6 e 7 |
| `layered-to-hexagonal` | Uma API em camadas refatorada em passos pequenos para portas e adaptadores, com regras de ArchUnit que passam a valer a cada passo. | 1, 6, 7 e 10 |
| `loan-approval` | Análise de empréstimos com entrada por REST e por arquivo CSV, dois adaptadores de persistência e regras de ArchUnit no build. | 5 a 7 e 10 |
| `cqrs-bank-statement` | Conta bancária com modelo de escrita separado do extrato, que é atualizado por eventos e pode ser reconstruído do zero. | 5 e 9 |
| `modular-marketplace` | Marketplace em um único deploy, com módulos de catálogo, pedidos e pagamentos que só se comunicam por APIs e eventos, limites verificados por testes e decisões em ADRs. | 3 a 10 |

---

## Segurança de APIs

Materiais de estudo sobre segurança de APIs com Spring Boot.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 e 2 cobrem os fundamentos; os itens 3 a 7, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Segurança de APIs](#1-segurança-de-apis) | Fundamentos |
| 2 | [OAuth2, JWT e mTLS](#2-oauth2-jwt-e-mtls) | Fundamentos |
| 3 | [Rate limit](#3-rate-limit) | Implementação |
| 4 | [Pix, QR Code e txid](#4-pix-qr-code-e-txid) | Implementação |
| 5 | [Segredos e configuração](#5-segredos-e-configuração) | Implementação |
| 6 | [Logs, LGPD e correlação](#6-logs-lgpd-e-correlação) | Implementação |
| 7 | [Kafka](#7-kafka) | Implementação |

### 1. Segurança de APIs

- 🎥 [API SECURITY na prática: como encontrar vulnerabilidades com OWASP](https://www.youtube.com/watch?v=h-cl_VMWpmo) `PT`\
  BOLA, controle de acesso e má configuração. É a base para entender falhas de autorização em APIs.
- 📄 [API1:2023 Broken Object Level Authorization (OWASP)](https://api-security.owasp.org/editions/2023/pt-pt/0xa1-broken-object-level-authorization/) `PT`\
  Leitura complementar. Explica por que um identificador conhecido não é uma autorização e trata de logs que expõem identificadores.

### 2. OAuth2, JWT e mTLS

- 🎥 [Implementando um servidor de autorização OAuth2 na prática](https://www.youtube.com/watch?v=alv0YgPDdOQ) `PT`\
  Fluxo `client_credentials` entre microsserviços e o que o token carrega (claims, `client_id`).
- 🎥 [Como implementar JWT no Spring Boot seguindo a RFC 8725](https://www.youtube.com/watch?v=sGCPBoCf4Bk) `PT`\
  Validação correta da assinatura e das claims, com a identidade tirada do token e não de um ID na URL.
- 🎥 [Autenticação e autorização no Spring Boot 3 com JWT](https://www.youtube.com/watch?v=fKZH5RzmMvc) `PT`\
  Versão mais básica do mesmo assunto.
- 🎥 [Mutual TLS (mTLS) Explained](https://www.youtube.com/watch?v=IN8XJECcL_A) `EN`\
  Introdução ao mTLS.
- 🎥 [mTLS Explained: The 30-Year-Old Fix Nobody Used](https://www.youtube.com/watch?v=qPjFV7Zbt8w) `EN`\
  Visão técnica: o handshake, o `CertificateRequest` e o que o mTLS prova.

### 3. Rate limit

- 🎥 [Spring Boot Rate Limiting com Bucket4j e Redis](https://www.youtube.com/watch?v=7dVehIwAB-s) `EN`\
  Filtro, contador no Redis e resposta `429`.
- 🎥 [Distributed Rate Limiting em Spring Boot](https://www.youtube.com/watch?v=OWP2q5of_r4) `EN`\
  A mesma ideia, com limite por cliente.
  > **Nota:** o exemplo limita por IP. Adapte-o para limitar por credencial, trocando o IP pelo identificador da credencial.

### 4. Pix, QR Code e txid

- 🎥 [Reutilização de Location no QR Code dinâmico (Curso API Efí Pay)](https://www.youtube.com/watch?v=8YDNjUFxC4o) `PT`\
  Conceitos de location, cobrança e `txid`.
- 📄 [POST /cob da API Pix do Banco Central](https://skmtc.dev/bacen/apis/api-pix/docs/cob/post)\
  Leitura complementar. Unicidade do `txid` por CPF/CNPJ do recebedor e validação feita pelo PSP.

### 5. Segredos e configuração

- 🎥 [Manage Secrets using Azure Key Vault for Spring Boot Applications](https://www.youtube.com/watch?v=_Qjowx9wTQY) `EN`\
  Boas práticas para tirar segredos do código-fonte e usar o Key Vault.
- 🎥 [Azure Key Vault Secrets in AKS: CSI Driver + Workload Identity](https://www.youtube.com/watch?v=AQP6qN9sF8Q) `EN`\
  Gestão de segredos nos pods.

### 6. Logs, LGPD e correlação

- 📄 [Mascaramento de segredos em logs Spring Boot com filtro Logback](https://community.nasscom.in/communities/application/secure-spring-boot-logs-automatic-masking-passwords-api-keys-and-tokens) `EN`\
  Técnica de mascaramento.
- 📄 [Correlation IDs com Micrometer Tracing e OpenTelemetry](https://www.cloudspress.com/implementing-correlation-ids-in-spring-boot-for-distributed-tracing/) `EN`\
  Uso do `traceId` como ID de correlação e do `traceparent` entre serviços.

### 7. Kafka

- 🎥 [Produzindo e consumindo mensagens com Kafka usando Spring Boot 3](https://www.youtube.com/watch?v=lU7IxE2ivis) `PT`\
  Produtor, consumidor e headers.
- 🎥 [Descomplicando Kafka: produtor, tópico, consumidor e mensagem](https://www.youtube.com/watch?v=_2Ugawe9WAY) `PT`\
  Conceitos introdutórios de Kafka.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio e use sempre dados fictícios.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `broken-api-lab` | API de contas com uma falha de BOLA, um teste que a explora e a correção. | 1 e 2 |
| `safe-logging-starter` | Starter Spring Boot que mascara CPF, tokens e senhas e inclui o `traceId` em cada log. | 6 |
| `credential-rate-limiter` | Filtro com Bucket4j e Redis que limita por `client_id` e responde `429` com `Retry-After`. | 2 e 3 |
| `zero-trust-services` | Dois serviços que se comunicam com mTLS e `client_credentials`, com testes de certificado inválido, token expirado e escopo errado. | 2 e 5 |
| `mini-pix-psp` | PSP simulado com cobranças Pix, QR Code, `txid` único por recebedor e eventos no Kafka. | 1 a 7 |

#### Etapas do `mini-pix-psp`

É o projeto principal, pois cobre a trilha inteira. Cada etapa já funciona sozinha:

1. **Cobranças:** `POST /cob` e `GET /cob/{txid}`, com PostgreSQL e `txid` único por recebedor.
2. **Autorização:** OAuth2 com JWT. O recebedor vem do token, e um teste prova que um cliente não lê a cobrança de outro.
3. **Proteção:** rate limit por credencial com Redis.
4. **Eventos:** o pagamento simulado publica `pix.recebido` no Kafka, e um consumidor idempotente envia o webhook ao recebedor.
5. **Observabilidade:** logs mascarados e o mesmo `traceId` da requisição HTTP até o consumidor.
6. **Endurecimento:** mTLS entre serviços e segredos fora do código.

### Leitura geral

- 📄 [API Security Best Practices (GeeksforGeeks)](https://www.geeksforgeeks.org/blogs/api-security-best-practices) `EN`\
  Visão geral das dez vulnerabilidades mais comuns em APIs e dos conceitos centrais de proteção.

---

## Mensageria

Materiais de estudo sobre comunicação assíncrona com RabbitMQ e Kafka em Spring Boot.

### Ordem sugerida

Siga a ordem da tabela: o item 1 cobre os fundamentos; os itens 2 a 4, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Filas e eventos](#1-filas-e-eventos) | Fundamentos |
| 2 | [RabbitMQ](#2-rabbitmq) | Implementação |
| 3 | [Kafka](#3-kafka) | Implementação |
| 4 | [Avro e Schema Registry](#4-avro-e-schema-registry) | Implementação |

### 1. Filas e eventos

- 🎥 [A diferença entre Kafka e RabbitMQ: quando e por que usar](https://www.youtube.com/watch?v=SPouPbmmCmM) `PT`\
  Compara os dois modelos de mensageria e os casos de uso de cada um.
- 📄 [Qual é a diferença entre o Kafka e o RabbitMQ? (AWS)](https://aws.amazon.com/pt/compare/the-difference-between-rabbitmq-and-kafka/) `PT`\
  Leitura complementar. Diferenças de arquitetura e de tratamento das mensagens.

### 2. RabbitMQ

- 🎥 [Enviando mensagens ao RabbitMQ utilizando Java com Spring Boot](https://www.youtube.com/watch?v=nPeNYHATc_E) `PT`\
  API que publica mensagens em duas filas. É a parte 3 de uma série.
- 📄 [RabbitMQ tutorial: Hello World (Spring AMQP)](https://www.rabbitmq.com/tutorials/tutorial-one-spring-amqp) `EN`\
  Tutorial oficial com um produtor e um consumidor.
- 📄 [RabbitMQ tutorial: Routing (Spring AMQP)](https://www.rabbitmq.com/tutorials/tutorial-four-spring-amqp) `EN`\
  Bindings e direct exchange para escolher quais mensagens cada fila recebe.

### 3. Kafka

- 🎥 [Produzindo e consumindo mensagens com Kafka usando Spring Boot 3](https://www.youtube.com/watch?v=lU7IxE2ivis) `PT`\
  Produtor, consumidor e headers.
- 📄 [Testing Spring Boot Kafka Listener using Testcontainers](https://testcontainers.com/guides/testing-spring-boot-kafka-listener-using-testcontainers/) `EN`\
  Implementação e teste de um listener com Kafka real em container.

### 4. Avro e Schema Registry

- 📄 [Confluent Cloud Schema Registry and Spring Boot](https://developer.confluent.io/courses/spring/cloud-schema-registry/) `EN`\
  Aula do curso oficial da Confluent sobre Schema Registry com Spring Boot.
- 📄 [Avro Schema Serializer and Deserializer](https://docs.confluent.io/platform/current/schema-registry/fundamentals/serdes-develop/serdes-avro.html) `EN`\
  Referência oficial. O que é Avro e como configurar produtor e consumidor.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `retry-dlq-lab` | Fila no RabbitMQ com novas tentativas, espera crescente e dead letter queue, além de um comando para reprocessar as mensagens. | 1 e 2 |
| `live-auction` | Leilão com lances no Kafka, particionados por item para garantir a ordem, e consumidores idempotentes. | 1 e 3 |
| `schema-evolution-lab` | Um evento em Avro que evolui em três versões, com testes de compatibilidade no Schema Registry e consumidores antigos ainda funcionando. | 3 e 4 |
| `fleet-tracker` | Rastreamento de veículos com posições em Avro no Kafka e alertas de velocidade enviados por filas do RabbitMQ. | 1 a 4 |

---

## Microsserviços

Materiais de estudo sobre microsserviços com Spring Boot: gateway, resiliência e observabilidade.

### Ordem sugerida

Siga a ordem da tabela: o item 1 cobre os fundamentos; os itens 2 a 4, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Fundamentos de microsserviços](#1-fundamentos-de-microsserviços) | Fundamentos |
| 2 | [API Gateway e autenticação](#2-api-gateway-e-autenticação) | Implementação |
| 3 | [Resiliência](#3-resiliência) | Implementação |
| 4 | [Observabilidade](#4-observabilidade) | Implementação |

### 1. Fundamentos de microsserviços

- 📄 [Introdução aos microsserviços no Azure](https://learn.microsoft.com/pt-br/azure/service-fabric/service-fabric-overview-microservices) `PT`\
  Compara monólito e microsserviços e explica o que caracteriza um microsserviço.
- 📄 [Microservices Guide (Martin Fowler)](https://martinfowler.com/microservices/) `EN`\
  Leitura complementar. Quando usar microsserviços e quando evitá-los.

### 2. API Gateway e autenticação

- 🎥 [Microservices com Spring Boot, Spring Cloud, Keycloak e Docker (Part I)](https://www.youtube.com/watch?v=5RLv7CJbo-Y) `PT`\
  Palestra com demonstração de microsserviços e Keycloak como gestão de identidade.
  > **Nota:** é de 2020. Use-a pelos conceitos e siga a documentação oficial na configuração.
- 📄 [Spring Cloud Gateway](https://docs.spring.io/spring-cloud-gateway/reference/index.html) `EN`\
  Referência oficial, com as variantes WebFlux e Web MVC.

### 3. Resiliência

- 🎥 [Spring Boot 3: Circuit Breakers using Resilience4J](https://www.youtube.com/watch?v=3-ChrD3Zosg) `EN`\
  Uso de circuit breakers com Resilience4j.
  > **Nota:** o material usa uma versão anterior do Spring Boot. Se o seu projeto usar a 4, confira os nomes dos starters.
- 📄 [Resilience4j: Getting Started (Spring Boot)](https://resilience4j.readme.io/docs/getting-started-3) `EN`\
  Configuração, anotações, métodos de fallback e ordem dos aspectos.

### 4. Observabilidade

- 🎥 [Dashboard de métricas com Spring Boot Actuator, Prometheus e Grafana](https://www.youtube.com/watch?v=K_EI1SxVQ5Q) `PT`\
  Configuração passo a passo do monitoramento de uma aplicação Spring.
- 📄 [Observability with Spring Boot 3](https://spring.io/blog/2022/10/12/observability-with-spring-boot-3/) `EN`\
  Métricas, logs e traces com a Observation API do Micrometer.
  > **Nota:** o material usa uma versão anterior do Spring Boot. Se o seu projeto usar a 4, confira os nomes dos starters.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `monolith-splitter` | Um monólito pequeno de biblioteca do qual se extrai um serviço por vez, com as decisões registradas em ADRs. | 1 |
| `chaos-lab` | Dois serviços com latência e falhas injetadas, comparando timeout, retry, circuit breaker e bulkhead sob carga. | 3 |
| `slo-dashboard` | Serviço com SLOs definidos, painel de latência e erros e um alerta que leva do gráfico ao trace da requisição. | 4 |
| `ticket-booking` | Venda de ingressos com gateway autenticado e serviços de eventos, reservas e pagamentos, usando saga com compensação quando o pagamento falha. | 1 a 4 |

---

## DevOps

Materiais de estudo sobre containers, CI/CD, Kubernetes e infraestrutura como código na AWS.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 e 2 cobrem os fundamentos; os itens 3 a 7, a implementação. O item 3 é uma alternativa ao 2, comum em empresas com infraestrutura própria.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Docker e Docker Compose](#1-docker-e-docker-compose) | Fundamentos |
| 2 | [GitHub Actions](#2-github-actions) | Fundamentos |
| 3 | [Jenkins](#3-jenkins) | Implementação |
| 4 | [Kubernetes](#4-kubernetes) | Implementação |
| 5 | [AWS com GitHub Actions](#5-aws-com-github-actions) | Implementação |
| 6 | [S3, Lambda e DynamoDB com Java](#6-s3-lambda-e-dynamodb-com-java) | Implementação |
| 7 | [Terraform](#7-terraform) | Implementação |

### 1. Docker e Docker Compose

- 🎥 [Docker do zero: containers, deploy e configuração na prática](https://www.youtube.com/watch?v=j9JDkrmil2A) `PT`\
  Criação de um Dockerfile, uso do Docker Compose e deploy.
- 📄 [Run a multi-container app with Compose](https://docs.docker.com/learn/content/run-a-multi-container-app-with-compose/) `EN`\
  Tutorial oficial. Conecta containers à mão e depois descreve tudo no `compose.yaml`.

### 2. GitHub Actions

- 📄 [Understanding GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions) `EN`\
  Workflows, jobs, steps e runners.
- 🎥 [CI e CD utilizando GitHub Actions e Kubernetes](https://www.youtube.com/watch?v=kfCe8TmOmxI) `PT`\
  Live longa que monta uma esteira com deploy em um cluster Kubernetes.
  > **Nota:** é de 2020. As versões das actions mudaram.

### 3. Jenkins

- 📄 [Build a Java app with Maven (Jenkins)](https://www.jenkins.io/doc/tutorials/build-a-java-app-with-maven/) `EN`\
  Tutorial oficial. Jenkins em Docker e um pipeline com build, testes e entrega.
- 📄 [Using a Jenkinsfile (Jenkins)](https://www.jenkins.io/doc/book/pipeline/jenkinsfile/) `EN`\
  Documentação oficial. Variáveis, credenciais, parâmetros e tratamento de falhas.

### 4. Kubernetes

- 📄 [Deployments (Kubernetes)](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) `EN`\
  Criação, atualização, rollback e escala de um Deployment.
- 📄 [Service (Kubernetes)](https://kubernetes.io/docs/concepts/services-networking/service/) `EN`\
  Como expor Pods na rede e os tipos de Service.
- 📄 [kind: Quick Start](https://kind.sigs.k8s.io/docs/user/quick-start/) `EN`\
  Criação de um cluster local e carregamento de imagens nele.

### 5. AWS com GitHub Actions

- 📄 [Moving an image through its lifecycle in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/getting-started-cli.html) `EN`\
  Criação do repositório, autenticação, push e pull de uma imagem.
- 📄 [Configurando o OpenID Connect no Amazon Web Services](https://docs.github.com/pt/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws) `PT`\
  Autenticação do workflow na AWS sem guardar chaves de acesso.

### 6. S3, Lambda e DynamoDB com Java

- 🎥 [AWS DynamoDB: como criar um CRUD com Spring Boot e Java 21](https://www.youtube.com/watch?v=qxSeffy6Nr4) `PT`\
  CRUD com Spring Cloud AWS em ambiente local, com LocalStack.
- 🎥 [Spring Boot + AWS EC2: um microsserviço com RDS, SNS, SQS e S3](https://www.youtube.com/watch?v=VdWh7HTTH9A) `PT`\
  Criação dos recursos no console e execução da aplicação na AWS.
- 📄 [Conceitos básicos do AWS SDK para Java 2.x](https://docs.aws.amazon.com/pt_br/sdk-for-java/latest/developer-guide/get-started.html) `PT`\
  Guia oficial para começar a usar o SDK.
- 📄 [Definir o manipulador da função do Lambda em Java (AWS)](https://docs.aws.amazon.com/pt_br/lambda/latest/dg/java-handler.html) `PT`\
  Documentação oficial. Estrutura do projeto, evento de entrada e uso do SDK na função.

### 7. Terraform

- 📄 [Get Started: AWS (Terraform)](https://developer.hashicorp.com/terraform/tutorials/aws-get-started) `EN`\
  Série oficial que cria, altera e destrói infraestrutura na AWS.
- 🎥 [GitHub Actions: Configure OIDC Authentication for AWS and Terraform](https://www.youtube.com/watch?v=USIVWqXVv_U) `EN`\
  Terraform autenticado na AWS por OIDC dentro do GitHub Actions.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `tiny-image-lab` | Uma mesma API empacotada de três formas, comparando tamanho e tempo de build, com multi-stage, usuário sem root e healthcheck. | 1 |
| `reusable-pipelines` | Workflows reutilizáveis de build, testes e análise de vulnerabilidades da imagem, consumidos por outro repositório. | 1 e 2 |
| `jenkins-as-code` | Jenkins em Docker configurado só por arquivos, com um pipeline de build, testes e publicação de imagem que sobrevive à recriação do servidor. | 1 e 3 |
| `zero-downtime-k8s` | Aplicação com probes, limites de recursos, autoscaling e rolling update, com um teste de carga que prova que nenhuma requisição falha no deploy. | 1 e 4 |
| `receipt-inbox` | Upload de recibos no S3 que dispara uma Lambda em Java, grava os metadados no DynamoDB e não duplica registros quando o evento se repete, com a infraestrutura em Terraform. | 6 e 7 |
| `preview-environments` | Ambiente temporário na AWS para cada pull request, criado com Terraform e destruído quando o PR é fechado. | 1, 2, 5 e 7 |

---

## System design

Materiais de estudo sobre como projetar sistemas escaláveis, disponíveis e resilientes, dos conceitos aos estudos de caso.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 5 cobrem os fundamentos; os itens 6 a 11, a implementação. Antes, é útil conhecer [bancos de dados](#bancos-de-dados); para aprofundar, siga para [mensageria](#mensageria), [microsserviços](#microsserviços) e [arquitetura de software](#arquitetura-de-software). O monitoramento está na seção de observabilidade da trilha de microsserviços.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Como abordar um problema](#1-como-abordar-um-problema) | Fundamentos |
| 2 | [Escalabilidade, latência e vazão](#2-escalabilidade-latência-e-vazão) | Fundamentos |
| 3 | [CAP, PACELC e consistência](#3-cap-pacelc-e-consistência) | Fundamentos |
| 4 | [Disponibilidade e failover](#4-disponibilidade-e-failover) | Fundamentos |
| 5 | [DNS, CDN e balanceamento de carga](#5-dns-cdn-e-balanceamento-de-carga) | Fundamentos |
| 6 | [Estratégias de cache](#6-estratégias-de-cache) | Implementação |
| 7 | [Filas, contrapressão e idempotência](#7-filas-contrapressão-e-idempotência) | Implementação |
| 8 | [Resiliência e limitação de carga](#8-resiliência-e-limitação-de-carga) | Implementação |
| 9 | [Antipadrões de desempenho](#9-antipadrões-de-desempenho) | Implementação |
| 10 | [Padrões de nuvem](#10-padrões-de-nuvem) | Implementação |
| 11 | [Estudo de caso](#11-estudo-de-caso) | Implementação |

### 1. Como abordar um problema

- 🎥 [System Design em entrevistas técnicas: como passar e se destacar](https://www.youtube.com/watch?v=KGG8OmURNsE) `PT`\
  Como estruturar a resposta, pontos de atenção e armadilhas comuns.
- 📄 [The System Design Primer](https://github.com/donnemartin/system-design-primer) `EN`\
  Referência da comunidade no GitHub, com roteiro de resolução, índice de tópicos e exercícios.

### 2. Escalabilidade, latência e vazão

- 🎥 [Escalar um servidor: limite, gargalo e vertical × horizontal](https://www.youtube.com/watch?v=yMEUGjPuWFs) `PT`\
  Por que a latência dispara antes do limite e como achar o gargalo, com medições em k6.

### 3. CAP, PACELC e consistência

- 🎥 [CAP e PACELC: os trade-offs dos sistemas distribuídos](https://www.youtube.com/watch?v=5FreTj2IAwQ) `PT`\
  O que significa cada propriedade e a escolha entre latência e consistência.
- 🎥 [Teorema CAP: esqueça tudo que você sabe](https://www.youtube.com/watch?v=b3CnZHINoYg) `PT`\
  Exemplos práticos, de caixas eletrônicos a réplicas de banco de dados.

### 4. Disponibilidade e failover

- 📄 [Availability patterns (System Design Primer)](https://github.com/donnemartin/system-design-primer#availability-patterns) `EN`\
  Failover ativo-passivo e ativo-ativo, replicação e disponibilidade em números, em sequência e em paralelo.
- 📄 [High Availability, Load Balancing, and Replication (PostgreSQL)](https://www.postgresql.org/docs/current/high-availability.html) `EN`\
  Os mesmos conceitos em um banco real: standby, replicação síncrona e failover.

### 5. DNS, CDN e balanceamento de carga

- 🎥 [Gateway, proxy reverso e load balancer](https://www.youtube.com/watch?v=2tAk-CVEfos) `PT`\
  Explicação curta do papel de cada um.
- 📄 [O que é balanceamento de carga? (AWS)](https://aws.amazon.com/pt/what-is/load-balancing/) `PT`\
  Algoritmos estáticos e dinâmicos e os tipos de balanceador.
- 📄 [O que é uma CDN? (AWS)](https://aws.amazon.com/pt/what-is/cdn/) `PT`\
  Benefícios, funcionamento e tipos de conteúdo entregues por uma CDN.
- 📄 [Using nginx as HTTP load balancer](https://nginx.org/en/docs/http/load_balancing.html) `EN`\
  Documentação oficial. Round-robin, least-connected, persistência de sessão e pesos.

### 6. Estratégias de cache

- 🎥 [Caching Strategies With Redis](https://www.youtube.com/watch?v=8A6s9d0jnWI) `EN`\
  Cache-aside e write-through em código, com TTL e os problemas de cada um.
- 📄 [Padrão Cache-Aside (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/patterns/cache-aside) `PT`\
  Funcionamento, problemas de consistência e expiração e quando não usar.

### 7. Filas, contrapressão e idempotência

- 🎥 [Idempotência explicada: o conceito que todo dev precisa dominar](https://www.youtube.com/watch?v=gR3Tsu2NTnw) `PT`\
  Por que repetir uma operação precisa ser seguro em filas, APIs e microsserviços.
- 📄 [Padrão de nivelamento de carga baseado em fila (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/patterns/queue-based-load-leveling) `PT`\
  Como uma fila absorve picos entre quem pede e quem processa.
- 📄 [Making retries safe with idempotent APIs (Amazon Builders' Library)](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) `EN`\
  Como a Amazon usa identificadores de requisição para tornar novas tentativas seguras.

### 8. Resiliência e limitação de carga

- 📄 [Tempos limite, novas tentativas e recuo com jitter (Amazon Builders' Library)](https://aws.amazon.com/pt/builders-library/timeouts-retries-and-backoff-with-jitter/) `PT`\
  Como escolher timeouts e repetir chamadas sem derrubar quem já está sobrecarregado.
- 📄 [Padrão de limitação (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/patterns/throttling) `PT`\
  Como controlar o consumo de recursos para o sistema continuar atendendo sob carga.
- 📄 [Padrões que dão suporte à confiabilidade (Azure Well-Architected)](https://learn.microsoft.com/pt-br/azure/well-architected/reliability/design-patterns) `PT`\
  Lista de padrões e o que cada um traz para a confiabilidade.

### 9. Antipadrões de desempenho

- 📄 [Testes de desempenho e antipadrões (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/antipatterns/) `PT`\
  Catálogo de práticas que só causam problemas sob carga real.
- 📄 [Antipadrão de número excessivo de novas tentativas (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/antipatterns/retry-storm/) `PT`\
  Um dos antipadrões em detalhe, da causa ao diagnóstico por telemetria.

### 10. Padrões de nuvem

- 📄 [Padrões de design de nuvem (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/patterns/) `PT`\
  Catálogo com sidecar, strangler fig, bulkhead, saga e outros. Leia o resumo de todos e aprofunde os que precisar.

### 11. Estudo de caso

- 🎥 [System Design Interview Walkthrough: Design Twitter](https://www.youtube.com/watch?v=Nfa-uUHuFHg) `EN`\
  Projeto completo de uma rede social, dos requisitos à arquitetura.
- 🎥 [Entrevista de System Design: o roadmap](https://www.youtube.com/watch?v=-NF06EaAr0I) `PT`\
  Live longa sobre o formato da entrevista, em que se pede para projetar sistemas como Instagram ou Uber.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `capacity-calculator` | Calculadora que recebe usuários, requisições e tamanho dos dados e estima vazão, armazenamento, banda e disponibilidade de componentes em série e em paralelo. | 1, 2 e 4 |
| `load-balancer-from-scratch` | Balanceador HTTP com round-robin e menor número de conexões, verificação de saúde e remoção de instâncias com falha durante um teste de carga. | 2, 4 e 5 |
| `cache-stampede-lab` | Endpoint lento com cache-aside que sofre avalanche quando uma chave popular expira, com três correções comparadas em gráficos. | 6 e 9 |
| `idempotent-checkout` | Checkout que recebe a mesma requisição várias vezes, com timeouts e quedas injetados, e nunca cobra em duplicidade. | 7 e 8 |
| `social-feed` | Feed de rede social com distribuição na escrita e na leitura, tratamento de contas com milhões de seguidores, documento de design e teste de carga que valida as estimativas. | 1 a 11 |

---

## IA com Java

Materiais de estudo sobre como integrar modelos de linguagem a aplicações Java com LangChain4j: RAG, agentes, MCP, segurança e observabilidade.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 a 3 cobrem os fundamentos; os itens 4 a 8, a implementação. É preciso saber criar uma API com Spring Boot ou Quarkus, vista na [trilha de Java](#java). A biblioteca muda rápido: na dúvida, siga a documentação oficial, não os vídeos.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Modelos de linguagem](#1-modelos-de-linguagem) | Fundamentos |
| 2 | [Primeiros passos com LangChain4j](#2-primeiros-passos-com-langchain4j) | Fundamentos |
| 3 | [AI Services e memória](#3-ai-services-e-memória) | Fundamentos |
| 4 | [RAG e embeddings](#4-rag-e-embeddings) | Implementação |
| 5 | [Tools e agentes](#5-tools-e-agentes) | Implementação |
| 6 | [Model Context Protocol](#6-model-context-protocol) | Implementação |
| 7 | [Segurança e guardrails](#7-segurança-e-guardrails) | Implementação |
| 8 | [Observabilidade e avaliação](#8-observabilidade-e-avaliação) | Implementação |

### 1. Modelos de linguagem

- 🎥 [O que é LLM e IA generativa?](https://www.youtube.com/watch?v=x1ranu_je74) `PT`\
  Diferença entre IA clássica e generativa, tokens e contexto.
- 📄 [O que é LLM? (AWS)](https://aws.amazon.com/pt/what-is/large-language-model/) `PT`\
  Como os modelos funcionam, como são treinados e onde são aplicados.

### 2. Primeiros passos com LangChain4j

- 🎥 [LangChain4j: use the power of LLMs in Java](https://www.youtube.com/watch?v=x8kkjmCZTaw) `EN`\
  O que é a biblioteca e sete demonstrações curtas em Spring Boot.
  > **Nota:** é de 2024. Os modelos e parte da API mudaram.
- 📄 [Get Started (LangChain4j)](https://docs.langchain4j.dev/get-started/) `EN`\
  Guia oficial, das dependências à primeira conversa com memória, inclusive com modelo local.
- 📄 [When to Use What (LangChain4j)](https://docs.langchain4j.dev/when-to-use-what/) `EN`\
  Guia oficial para escolher entre AI Services, agentes e a API de baixo nível.

### 3. AI Services e memória

- 📄 [AI Services (LangChain4j)](https://docs.langchain4j.dev/tutorials/ai-services/) `EN`\
  Documentação oficial. Uma interface Java como contrato com o modelo, com mensagens de sistema e tipos de retorno.
- 📄 [Chat Memory (LangChain4j)](https://docs.langchain4j.dev/tutorials/chat-memory/) `EN`\
  Documentação oficial. Memória e histórico, política de descarte e persistência.

### 4. RAG e embeddings

- 🎥 [Retrieval-Augmented Generation in Java in half an hour](https://www.youtube.com/watch?v=0yJV7iW1hFk) `EN`\
  Aplicação de RAG com Easy RAG, banco vetorial e modelo pequeno, tudo local em Docker.
- 📄 [O que é RAG? (AWS)](https://aws.amazon.com/pt/what-is/retrieval-augmented-generation/) `PT`\
  O conceito e os benefícios em relação a usar só o modelo.
- 📄 [RAG (LangChain4j)](https://docs.langchain4j.dev/tutorials/rag/) `EN`\
  Documentação oficial. Indexação, recuperação e as versões simples, ingênua e avançada.

### 5. Tools e agentes

- 🎥 [Java Agentes: um trem que faz sozinho com Spring e LangChain4j](https://www.youtube.com/watch?v=NBFTJi6jCDc) `PT`\
  Palestra do TDC sobre agentes que decidem e agem, com Spring Boot e RAG.
- 📄 [Tools (LangChain4j)](https://docs.langchain4j.dev/tutorials/tools/) `EN`\
  Documentação oficial. Métodos Java que o modelo pode pedir para executar.
- 📄 [AI Agents in Java (LangChain4j)](https://docs.langchain4j.dev/tutorials/ai-agents-in-java/) `EN`\
  Documentação oficial. AI Service com tools, workflows e agente supervisor.

### 6. Model Context Protocol

- 🎥 [Tools, MCP and Agents with LangChain4j](https://www.youtube.com/watch?v=O_J30kZc0rw) `EN`\
  Métodos anotados com `@Tool`, uso de MCP e um agente supervisor.
- 🎥 [Build an MCP Server with Spring Boot](https://www.youtube.com/watch?v=kfj0mS6O0yE) `EN`\
  Servidor MCP construído do zero com Spring AI.
- 📄 [Architecture overview (MCP)](https://modelcontextprotocol.io/docs/learn/architecture) `EN`\
  Documentação oficial. Participantes, camadas e protocolo de dados.
- 📄 [Model Context Protocol (LangChain4j)](https://docs.langchain4j.dev/tutorials/mcp/) `EN`\
  Documentação oficial. Cliente MCP, transporte e aprovação de chamadas.

### 7. Segurança e guardrails

- 📄 [Top 10 for LLM Applications 2026 (OWASP)](https://genai.owasp.org/top-10-for-llm-applications-2026/) `EN`\
  Os dez riscos mais críticos, como injeção de prompt e vazamento de dados sensíveis.
- 📄 [LLM01:2026 Prompt Injection (OWASP)](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) `EN`\
  Injeção direta e indireta, cenários de ataque e estratégias de mitigação.
- 📄 [Guardrails (LangChain4j)](https://docs.langchain4j.dev/tutorials/guardrails/) `EN`\
  Documentação oficial. Validação de entradas e saídas e como testá-la.

### 8. Observabilidade e avaliação

- 📄 [Observability (LangChain4j)](https://docs.langchain4j.dev/tutorials/observability/) `EN`\
  Documentação oficial. Eventos e listeners para chamadas ao modelo, AI Services e RAG.
- 📄 [Evaluation (LangChain4j)](https://docs.langchain4j.dev/tutorials/evaluation/) `EN`\
  Documentação oficial. Diferença entre testar e avaliar e por que repetir as execuções.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `invoice-extractor` | Extração de dados de notas em texto livre para um objeto Java validado, com um conjunto de exemplos que mede a taxa de acerto. | 1 a 3 e 8 |
| `docs-with-sources` | Perguntas e respostas sobre documentos próprios que cita o trecho usado e diz quando não sabe, comparando tamanhos de fragmento. | 1 a 4 |
| `prompt-injection-range` | Assistente vulnerável, uma coleção de ataques diretos e indiretos e guardrails que os bloqueiam, com a taxa de sucesso antes e depois. | 3, 4 e 7 |
| `calendar-mcp-server` | Servidor MCP em Java para uma agenda, com ferramentas de leitura e de escrita e permissão mínima para cada cliente. | 5 a 7 |
| `support-agent` | Agente de suporte que consulta a base de conhecimento e pedidos fictícios, pede aprovação humana para reembolsos e tem limite de custo, repetição em falhas e rastreamento de cada decisão. | 1 a 8 |

---

## Python

Materiais de estudo sobre Python, dos fundamentos aos dashboards com Streamlit.

### Ordem sugerida

Siga a ordem da tabela: os itens 1 e 2 cobrem os fundamentos; os itens 3 a 5, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Fundamentos e estruturas de dados](#1-fundamentos-e-estruturas-de-dados) | Fundamentos |
| 2 | [Funções](#2-funções) | Fundamentos |
| 3 | [Interfaces com Tkinter](#3-interfaces-com-tkinter) | Implementação |
| 4 | [Consumo de APIs](#4-consumo-de-apis) | Implementação |
| 5 | [Dashboards com Streamlit](#5-dashboards-com-streamlit) | Implementação |

### 1. Fundamentos e estruturas de dados

- 📄 [O tutorial do Python](https://docs.python.org/pt-br/3/tutorial/index.html) `PT`\
  Tutorial oficial, da sintaxe básica às exceções e classes.
- 📄 [Estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html) `PT`\
  Listas, tuplas, conjuntos, dicionários e técnicas de iteração.

### 2. Funções

- 🎥 [Python Intermediário: como usar *args e **kwargs](https://www.youtube.com/watch?v=_Yud0vwb4LU) `PT`\
  Funções que recebem um número indeterminado de argumentos.
- 🎥 [Aula 4.7: **kwargs](https://www.youtube.com/watch?v=Y2KIzdjXKi4) `PT`\
  Aula curta, só sobre `**kwargs`, de um curso para iniciantes.

### 3. Interfaces com Tkinter

- 🎥 [Calculadora com Python e Tkinter](https://www.youtube.com/watch?v=J_ThzcfytGk) `PT`\
  Posicionamento dos elementos e bind de eventos em uma calculadora completa.

### 4. Consumo de APIs

- 📄 [5 day weather forecast (OpenWeather)](https://openweathermap.org/api/forecast5) `EN`\
  Parâmetros, exemplos de chamada e formato da resposta da API de previsão.

### 5. Dashboards com Streamlit

- 🎥 [Upload de arquivo e apresentação de gráfico com Streamlit, Plotly e Pandas](https://www.youtube.com/watch?v=6fvxp4a1NlM) `PT`\
  Página que lê um CSV, gera um DataFrame e mostra um gráfico interativo.
- 📄 [Chart elements (Streamlit)](https://docs.streamlit.io/develop/api-reference/charts) `EN`\
  Referência oficial dos gráficos disponíveis, inclusive Plotly.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `log-analyzer` | Script que lê um arquivo de log e mostra os erros mais frequentes e os horários de pico, usando dicionários, conjuntos e funções puras. | 1 e 2 |
| `pomodoro-timer` | Cronômetro em Tkinter com ciclos configuráveis e histórico salvo em JSON. | 1 a 3 |
| `github-stats-cli` | Ferramenta que consulta a API do GitHub com paginação, cache local e tratamento do limite de requisições. | 1, 2 e 4 |
| `city-bikes-monitor` | Dashboard em Streamlit com dados de uma API pública de bicicletas compartilhadas, com mapa, filtros e cache. | 1, 2, 4 e 5 |

---

## Claude Code

Materiais de estudo sobre o Claude Code, do primeiro projeto às extensões.

### Ordem sugerida

Siga a ordem da tabela: o item 1 cobre os fundamentos; os itens 2 a 4, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Primeiros passos](#1-primeiros-passos) | Fundamentos |
| 2 | [Formas de estender](#2-formas-de-estender) | Implementação |
| 3 | [Skills e subagentes](#3-skills-e-subagentes) | Implementação |
| 4 | [Hooks e plugins](#4-hooks-e-plugins) | Implementação |

### 1. Primeiros passos

- 🎥 [Claude Code Tutorial Completo em Português: do zero ao primeiro projeto](https://www.youtube.com/watch?v=Vo5ePeM3C3U) `PT`\
  Instalação, comandos essenciais e configuração de um `CLAUDE.md`.
- 🎥 [Claude Code na prática](https://www.youtube.com/watch?v=up0mBlQVYuE) `PT`\
  Modos, comandos, skills, modelos e tokens.

### 2. Formas de estender

- 📄 [Extend Claude Code](https://code.claude.com/docs/en/features-overview) `EN`\
  Quando usar `CLAUDE.md`, skills, subagentes, MCP e hooks, e o custo de contexto de cada um.

### 3. Skills e subagentes

- 📄 [Extend Claude with skills](https://code.claude.com/docs/en/skills) `EN`\
  Criação, configuração e avaliação de skills.
- 📄 [Create custom subagents](https://code.claude.com/docs/en/sub-agents) `EN`\
  Criação e configuração de subagentes, com exemplos.

### 4. Hooks e plugins

- 📄 [Interceptar e controlar o comportamento do agente com hooks](https://code.claude.com/docs/pt/agent-sdk/hooks) `PT`\
  Hooks disponíveis, configuração e exemplos.
  > **Nota:** a página trata dos hooks no Agent SDK.
- 📄 [Referência de manifesto de plugin](https://code.claude.com/docs/pt/plugins/manifest-reference) `PT`\
  Campos e regras do arquivo de manifesto de um plugin.

### Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `commit-guard` | Hook que bloqueia commits com segredos ou direto na `main`, com a configuração versionada no projeto. | 1 e 4 |
| `release-notes-skill` | Skill que lê o histórico do Git e escreve as notas da versão em um formato fixo, com um script de apoio. | 2 e 3 |
| `review-crew` | Subagentes de segurança, testes e legibilidade que revisam um diff e entregam um relatório único. | 2 e 3 |
| `team-toolkit-plugin` | Plugin que reúne skills, subagentes e hooks e pode ser instalado em qualquer projeto. | 1 a 4 |
