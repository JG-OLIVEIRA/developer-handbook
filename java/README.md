# Java: trilha de estudos

Materiais de estudo sobre a linguagem Java, o build com Maven, APIs REST com Spring Boot, relacionamentos e consultas com JPA e interfaces gráficas com JavaFX.

## Ordem sugerida

Siga a ordem da tabela: os itens 1 a 7 cobrem os fundamentos; os itens 8 a 13, a implementação. Os itens 5 a 8 formam uma sequência sobre relacionamentos e o problema N+1. O item 13 só depende dos itens 1 e 2, então pode ser feito antes ou deixado de lado se o foco for backend.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Orientação a objetos](#1-orientação-a-objetos) | Fundamentos |
| 2 | [Maven](#2-maven) | Fundamentos |
| 3 | [API REST com Spring Boot](#3-api-rest-com-spring-boot) | Fundamentos |
| 4 | [Persistência com JPA e MongoDB](#4-persistência-com-jpa-e-mongodb) | Fundamentos |
| 5 | [Relacionamentos entre entidades](#5-relacionamentos-entre-entidades) | Fundamentos |
| 6 | [Carregamento lazy e eager](#6-carregamento-lazy-e-eager) | Fundamentos |
| 7 | [Problema N+1](#7-problema-n1) | Fundamentos |
| 8 | [Estratégias de busca com JPA](#8-estratégias-de-busca-com-jpa) | Implementação |
| 9 | [Migrações com Flyway](#9-migrações-com-flyway) | Implementação |
| 10 | [Validação e tratamento de erros](#10-validação-e-tratamento-de-erros) | Implementação |
| 11 | [Documentação com OpenAPI](#11-documentação-com-openapi) | Implementação |
| 12 | [Testes de integração](#12-testes-de-integração) | Implementação |
| 13 | [Interfaces gráficas com JavaFX](#13-interfaces-gráficas-com-javafx) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Orientação a objetos

- 🎥 [Curso de Java: Introdução à Orientação a Objetos](https://www.youtube.com/watch?v=cVQ3bGsBvQY) `PT`\
  Classes, objetos, atributos, métodos e instâncias.

## 2. Maven

- 🎥 [Apache Maven: conceito, dependências e pom.xml](https://www.youtube.com/watch?v=6wtWu6C0tYQ) `PT`\
  O que é o Maven, como ele gerencia dependências e o papel do `pom.xml`.
- 🎥 [Gerenciamento de dependências e automação de build com Maven](https://www.youtube.com/watch?v=Ef1R9UZYZ4s) `PT`\
  Construção do projeto e criação do executável.
- 📄 [Introduction to the POM](https://maven.apache.org/guides/introduction/introduction-to-the-pom.html) `EN`\
  Leitura complementar. POM mínimo, Super POM, herança e agregação de módulos.

## 3. API REST com Spring Boot

- 🎥 [Rest API do zero ao CRUD com Spring Boot](https://www.youtube.com/watch?v=eCriGGXSrbw) `PT`\
  Primeira API REST, reunindo Spring MVC, Spring Data JPA, Lombok e Postman.

## 4. Persistência com JPA e MongoDB

- 🎥 [Como criar um CRUD usando JPA com Hibernate e Spring Boot](https://www.youtube.com/watch?v=WGZZOUmU_VI) `PT`\
  Entidades, repositórios e as operações básicas em um projeto criado do zero.
- 📄 [Accessing Data with MongoDB](https://spring.io/guides/gs/accessing-data-mongodb/) `EN`\
  Guia oficial. Entidade, `MongoRepository` e consultas derivadas do nome do método.

## 5. Relacionamentos entre entidades

- 🎥 [Spring Data - Relacionamento One To Many](https://www.youtube.com/watch?v=VZ8re3nNTTA) `PT`\
  Criação de um relacionamento um para muitos com Spring Data JPA e conversão da lista com ModelMapper.
- 🎥 [Spring Data JPA - Many to Many (muitos para muitos)](https://www.youtube.com/watch?v=4Imjdl6spwY) `PT`\
  Implementação de um relacionamento muitos para muitos, com o código no GitHub.
- 📄 [Associations (A Short Guide to Hibernate 7)](https://docs.hibernate.org/orm/7.4/introduction/html_single/#associations) `EN`\
  Guia oficial. Lado dono da associação, `mappedBy` e por que só as mudanças no lado dono chegam ao banco.
- 📄 [The best way to map a @OneToMany relationship](https://vladmihalcea.com/the-best-way-to-map-a-onetomany-association-with-jpa-and-hibernate/) `EN`\
  Artigo do Vlad Mihalcea que compara o SQL gerado por `@OneToMany` unidirecional, com `@JoinColumn` e bidirecional.

## 6. Carregamento lazy e eager

- 🎥 [Inicializando atributos Lazy](https://www.youtube.com/watch?v=E-rmoyyYKvw) `PT`\
  O erro "could not initialize proxy - no Session", atributos lazy carregados sem querer e como tratar os dois casos.
- 📄 [Proxies and lazy fetching (A Short Guide to Hibernate 7)](https://docs.hibernate.org/orm/7.4/introduction/html_single/#proxies-and-lazy-fetching) `EN`\
  Guia oficial. Como funcionam os proxies e por que acessá-los após o fim da sessão lança `LazyInitializationException`.
- 📄 [Open EntityManager in View (Spring Boot)](https://docs.spring.io/spring-boot/reference/data/sql.html#data.sql.jpa-and-spring-data.open-entity-manager-in-view) `EN`\
  Referência oficial. O padrão que permite carregamento lazy na camada web, ativo por padrão, e como desligá-lo com `spring.jpa.open-in-view`.

## 7. Problema N+1

- 🎥 [O problema do n mais 1](https://www.youtube.com/watch?v=JFmyDZT_czs) `PT`\
  Por que uma consulta JPA pode gerar muitas outras e como resolver com `fetch`.
  > **Nota:** o vídeo é de 2014. O conceito continua válido, mas siga a documentação atual para configuração e imports.
- 🎥 [The N+1 Query Problem in Spring Data JPA](https://www.youtube.com/watch?v=NNYaknokxeI) `EN`\
  Vídeo curto e recente. Causa do problema, como percebê-lo no log de SQL e correção com `JOIN FETCH` e `@EntityGraph`.
- 📄 [N+1 query problem with JPA and Hibernate](https://vladmihalcea.com/n-plus-1-query-problem/) `EN`\
  Artigo do Vlad Mihalcea que reproduz o problema em SQL puro e com JPA, tanto com `FetchType.EAGER` quanto com `FetchType.LAZY`.

## 8. Estratégias de busca com JPA

- 🎥 [JOIN FETCH with Hibernate - The end of n+1 select issues](https://www.youtube.com/watch?v=QAaTLLYdHJ0) `EN`\
  Como indicar em cada consulta quais relacionamentos carregar com `JOIN FETCH`.
- 📄 [Association fetching (A Short Guide to Hibernate 7)](https://docs.hibernate.org/orm/7.4/introduction/html_single/#association-fetching) `EN`\
  Guia oficial. Compara busca em lote, por subselect e por join, e recomenda mapear como lazy e pedir o join onde for preciso.
- 📄 [Configuring Fetch- and LoadGraphs (Spring Data JPA)](https://docs.spring.io/spring-data/jpa/reference/jpa/query-methods.html#jpa.entity-graph) `EN`\
  Referência oficial. `@EntityGraph` nos métodos do repositório, com grafo nomeado ou `attributePaths`.
- 📄 [Spring Data JPA MultipleBagFetchException](https://vladmihalcea.com/spring-data-jpa-multiplebagfetchexception/) `EN`\
  Artigo do Vlad Mihalcea sobre o erro ao buscar duas listas de uma vez e a solução com duas consultas, sem produto cartesiano.

## 9. Migrações com Flyway

- 🎥 [Criando migrations com Flyway no seu projeto Java Spring e PostgreSQL](https://www.youtube.com/watch?v=LX5jaieOIAk) `PT`\
  Criação e gerenciamento de migrations em um projeto Spring.
- 📄 [Database Initialization (Spring Boot)](https://docs.spring.io/spring-boot/how-to/data-initialization.html) `EN`\
  Leitura complementar. Nome e local dos scripts e por que não misturar Flyway com `schema.sql`.

## 10. Validação e tratamento de erros

- 🎥 [Como lidar com exceções do jeito certo no Spring Boot](https://www.youtube.com/watch?v=flACDehG04A) `PT`\
  Tratamento de erros centralizado com `@RestControllerAdvice`.
- 📄 [Validation (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-validation.html) `EN`\
  Validação com `@Valid` e as exceções que cada forma de uso lança.
- 📄 [Error Responses (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html) `EN`\
  Respostas de erro padronizadas com `ProblemDetail`.

## 11. Documentação com OpenAPI

- 🎥 [Documentando uma API no Spring Boot 3 com SpringDoc e Swagger](https://www.youtube.com/watch?v=rFG2-_Wj4x0) `PT`\
  Configuração do springdoc e documentação dos endpoints.
  > **Nota:** o material usa uma versão anterior do Spring Boot. Se o seu projeto usar a 4, confira os nomes dos starters.
- 📄 [springdoc-openapi FAQ](https://springdoc.org/faq) `EN`\
  Leitura complementar. Dúvidas comuns de configuração do springdoc.

## 12. Testes de integração

- 🎥 [Spring Boot Testcontainers: Integration Testing made easy!](https://www.youtube.com/watch?v=erp-7MCK5BU) `EN`\
  Testes de repositório e de controller com um PostgreSQL real em container.
- 📄 [Testcontainers (Spring Boot)](https://docs.spring.io/spring-boot/reference/testing/testcontainers.html) `EN`\
  Referência oficial. Containers como beans, extensão do JUnit e service connections.
- 📄 [Repository integration tests with Hibernate Statistics](https://www.codecentric.de/en/knowledge-hub/blog/count-your-queries-repository-integration-tests-hibernate-statistics) `EN`\
  Artigo da codecentric que conta as consultas nos testes de repositório para evitar que o N+1 volte.

## 13. Interfaces gráficas com JavaFX

- 📄 [Getting Started with JavaFX](https://openjfx.io/openjfx-docs/) `EN`\
  Guia oficial para criar e executar um projeto JavaFX, inclusive com Maven.
- 🎥 [Convertendo o projeto para Maven: Show do Milhão em JavaFX](https://www.youtube.com/watch?v=tOKZDOVt8o8) `PT`\
  Aula curta que converte um projeto JavaFX para Maven.

---

## Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `bank-account-simulator` | Contas corrente e poupança no terminal, com herança, polimorfismo, exceções próprias e testes. | 1 |
| `csv-report-cli` | Ferramenta de linha de comando que resume um CSV de gastos, empacotada com Maven em um JAR executável. | 1 e 2 |
| `kanban-desktop` | Quadro de tarefas em JavaFX com arrastar e soltar e dados salvos em arquivo. | 1, 2 e 13 |
| `url-shortener` | Encurtador de links com validação da URL, expiração e contagem de acessos. | 3, 4 e 10 |
| `course-enrollment-api` | Matrícula de alunos em turmas, com nota e data guardadas na entidade de ligação, controle de vagas e remoção que não deixa registros órfãos. | 3 a 5 |
| `recipe-catalog` | Catálogo de receitas em MongoDB com busca por ingredientes, paginação e contrato OpenAPI com exemplos. | 3, 4, 10 e 11 |
| `personal-finance-desktop` | Controle financeiro em JavaFX com gráficos, filtros e projeto Maven dividido em módulos de domínio e interface. | 1, 2 e 13 |
| `n-plus-one-lab` | Blog com milhares de posts, comentários e tags em que a mesma listagem existe com N+1, `JOIN FETCH`, `@EntityGraph` e busca em lote, com um relatório do número de consultas e do tempo de cada versão. | 4 a 8 |
| `legacy-schema-migration` | Banco já populado que muda de estrutura em várias migrações Flyway, sem perder dados, com testes que verificam cada etapa. | 4, 9 e 12 |
| `clinic-scheduler` | Agenda de consultas que impede horários em conflito mesmo com requisições simultâneas, com erros padronizados e testes em PostgreSQL real. | 3 a 5 e 9 a 12 |
| `music-streaming-catalog` | Catálogo de artistas, álbuns, faixas e playlists com listagens paginadas, `open-in-view` desligado e um limite de consultas por endpoint verificado nos testes. | 3 a 12 |
