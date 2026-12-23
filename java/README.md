# Java: trilha de estudos

Materiais de estudo sobre a linguagem Java, o build com Maven, APIs REST com Spring Boot e interfaces gráficas com JavaFX.

## Ordem sugerida

Siga a ordem da tabela: os itens 1 a 4 cobrem os fundamentos; os itens 5 a 9, a implementação. O item 9 só depende dos itens 1 e 2, então pode ser feito antes ou deixado de lado se o foco for backend.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Orientação a objetos](#1-orientação-a-objetos) | Fundamentos |
| 2 | [Maven](#2-maven) | Fundamentos |
| 3 | [API REST com Spring Boot](#3-api-rest-com-spring-boot) | Fundamentos |
| 4 | [Persistência com JPA e MongoDB](#4-persistência-com-jpa-e-mongodb) | Fundamentos |
| 5 | [Migrações com Flyway](#5-migrações-com-flyway) | Implementação |
| 6 | [Validação e tratamento de erros](#6-validação-e-tratamento-de-erros) | Implementação |
| 7 | [Documentação com OpenAPI](#7-documentação-com-openapi) | Implementação |
| 8 | [Testes de integração](#8-testes-de-integração) | Implementação |
| 9 | [Interfaces gráficas com JavaFX](#9-interfaces-gráficas-com-javafx) | Implementação |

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

## 5. Migrações com Flyway

- 🎥 [Criando migrations com Flyway no seu projeto Java Spring e PostgreSQL](https://www.youtube.com/watch?v=LX5jaieOIAk) `PT`\
  Criação e gerenciamento de migrations em um projeto Spring.
- 📄 [Database Initialization (Spring Boot)](https://docs.spring.io/spring-boot/how-to/data-initialization.html) `EN`\
  Leitura complementar. Nome e local dos scripts e por que não misturar Flyway com `schema.sql`.

## 6. Validação e tratamento de erros

- 🎥 [Como lidar com exceções do jeito certo no Spring Boot](https://www.youtube.com/watch?v=flACDehG04A) `PT`\
  Tratamento de erros centralizado com `@RestControllerAdvice`.
- 📄 [Validation (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-validation.html) `EN`\
  Validação com `@Valid` e as exceções que cada forma de uso lança.
- 📄 [Error Responses (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html) `EN`\
  Respostas de erro padronizadas com `ProblemDetail`.

## 7. Documentação com OpenAPI

- 🎥 [Documentando uma API no Spring Boot 3 com SpringDoc e Swagger](https://www.youtube.com/watch?v=rFG2-_Wj4x0) `PT`\
  Configuração do springdoc e documentação dos endpoints.
  > **Nota:** o material usa uma versão anterior do Spring Boot. Se o seu projeto usar a 4, confira os nomes dos starters.
- 📄 [springdoc-openapi FAQ](https://springdoc.org/faq) `EN`\
  Leitura complementar. Dúvidas comuns de configuração do springdoc.

## 8. Testes de integração

- 🎥 [Spring Boot Testcontainers: Integration Testing made easy!](https://www.youtube.com/watch?v=erp-7MCK5BU) `EN`\
  Testes de repositório e de controller com um PostgreSQL real em container.
- 📄 [Testcontainers (Spring Boot)](https://docs.spring.io/spring-boot/reference/testing/testcontainers.html) `EN`\
  Referência oficial. Containers como beans, extensão do JUnit e service connections.

## 9. Interfaces gráficas com JavaFX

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
| `kanban-desktop` | Quadro de tarefas em JavaFX com arrastar e soltar e dados salvos em arquivo. | 1, 2 e 9 |
| `url-shortener` | Encurtador de links com validação da URL, expiração e contagem de acessos. | 3, 4 e 6 |
| `recipe-catalog` | Catálogo de receitas em MongoDB com busca por ingredientes, paginação e contrato OpenAPI com exemplos. | 3, 4, 6 e 7 |
| `personal-finance-desktop` | Controle financeiro em JavaFX com gráficos, filtros e projeto Maven dividido em módulos de domínio e interface. | 1, 2 e 9 |
| `legacy-schema-migration` | Banco já populado que muda de estrutura em várias migrações Flyway, sem perder dados, com testes que verificam cada etapa. | 4, 5 e 8 |
| `clinic-scheduler` | Agenda de consultas que impede horários em conflito mesmo com requisições simultâneas, com erros padronizados e testes em PostgreSQL real. | 3 a 8 |
