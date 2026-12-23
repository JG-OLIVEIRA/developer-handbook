# Spring Boot: trilha de estudos

Materiais de estudo sobre APIs REST com Spring Boot, da primeira rota aos testes de integração.

## Ordem sugerida

Siga a ordem da tabela: os itens 1 e 2 cobrem os fundamentos; os itens 3 a 6, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [API REST](#1-api-rest) | Fundamentos |
| 2 | [Persistência com JPA e MongoDB](#2-persistência-com-jpa-e-mongodb) | Fundamentos |
| 3 | [Migrações com Flyway](#3-migrações-com-flyway) | Implementação |
| 4 | [Validação e tratamento de erros](#4-validação-e-tratamento-de-erros) | Implementação |
| 5 | [Documentação com OpenAPI](#5-documentação-com-openapi) | Implementação |
| 6 | [Testes de integração](#6-testes-de-integração) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. API REST

- 🎥 [Rest API do zero ao CRUD com Spring Boot](https://www.youtube.com/watch?v=eCriGGXSrbw) `PT`\
  Primeira API REST, reunindo Spring MVC, Spring Data JPA, Lombok e Postman.

## 2. Persistência com JPA e MongoDB

- 🎥 [Como criar um CRUD usando JPA com Hibernate e Spring Boot](https://www.youtube.com/watch?v=WGZZOUmU_VI) `PT`\
  Entidades, repositórios e as operações básicas em um projeto criado do zero.
- 📄 [Accessing Data with MongoDB](https://spring.io/guides/gs/accessing-data-mongodb/) `EN`\
  Guia oficial. Entidade, `MongoRepository` e consultas derivadas do nome do método.

## 3. Migrações com Flyway

- 🎥 [Criando migrations com Flyway no seu projeto Java Spring e PostgreSQL](https://www.youtube.com/watch?v=LX5jaieOIAk) `PT`\
  Criação e gerenciamento de migrations em um projeto Spring.
- 📄 [Database Initialization (Spring Boot)](https://docs.spring.io/spring-boot/how-to/data-initialization.html) `EN`\
  Leitura complementar. Nome e local dos scripts e por que não misturar Flyway com `schema.sql`.

## 4. Validação e tratamento de erros

- 🎥 [Como lidar com exceções do jeito certo no Spring Boot](https://www.youtube.com/watch?v=flACDehG04A) `PT`\
  Tratamento de erros centralizado com `@RestControllerAdvice`.
- 📄 [Validation (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-validation.html) `EN`\
  Validação com `@Valid` e as exceções que cada forma de uso lança.
- 📄 [Error Responses (Spring Framework)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html) `EN`\
  Respostas de erro padronizadas com `ProblemDetail`.

## 5. Documentação com OpenAPI

- 🎥 [Documentando uma API no Spring Boot 3 com SpringDoc e Swagger](https://www.youtube.com/watch?v=rFG2-_Wj4x0) `PT`\
  Configuração do springdoc e documentação dos endpoints.
  > **Nota:** o material usa uma versão anterior do Spring Boot. Os repositórios mais novos usam a 4, então confira os nomes dos starters.
- 📄 [springdoc-openapi FAQ](https://springdoc.org/faq) `EN`\
  Leitura complementar. Dúvidas comuns de configuração do springdoc.

## 6. Testes de integração

- 🎥 [Spring Boot Testcontainers: Integration Testing made easy!](https://www.youtube.com/watch?v=erp-7MCK5BU) `EN`\
  Testes de repositório e de controller com um PostgreSQL real em container.
- 📄 [Testcontainers (Spring Boot)](https://docs.spring.io/spring-boot/reference/testing/testcontainers.html) `EN`\
  Referência oficial. Containers como beans, extensão do JUnit e service connections.

---

## Repositórios

Meus repositórios em que os temas desta trilha aparecem na prática.

| Repositório | O que pratica | Seções |
|-------------|---------------|--------|
| [`planner-api`](https://github.com/JG-OLIVEIRA/planner-api) | API de viagens com participantes, atividades e links, migrações Flyway e tratamento global de erros. | 1 a 4 |
| [`currency-converter`](https://github.com/JG-OLIVEIRA/currency-converter) | Conversão de moedas com consumo de API externa, histórico em H2 e testes de controller e serviço. | 1, 2 e 4 a 6 |
| [`product-service`](https://github.com/JG-OLIVEIRA/product-service) | Cadastro de produtos com MongoDB, springdoc e Testcontainers. | 1, 2, 5 e 6 |
| [`inventory-service`](https://github.com/JG-OLIVEIRA/inventory-service) | Consulta de estoque com MySQL, Flyway, springdoc e Testcontainers. | 1 a 3, 5 e 6 |
