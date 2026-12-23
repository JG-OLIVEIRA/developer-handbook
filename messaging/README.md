# Mensageria: trilha de estudos

Materiais de estudo sobre comunicação assíncrona com RabbitMQ e Kafka em Spring Boot.

## Ordem sugerida

Siga a ordem da tabela: o item 1 cobre os fundamentos; os itens 2 a 4, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Filas e eventos](#1-filas-e-eventos) | Fundamentos |
| 2 | [RabbitMQ](#2-rabbitmq) | Implementação |
| 3 | [Kafka](#3-kafka) | Implementação |
| 4 | [Avro e Schema Registry](#4-avro-e-schema-registry) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Filas e eventos

- 🎥 [A diferença entre Kafka e RabbitMQ: quando e por que usar](https://www.youtube.com/watch?v=SPouPbmmCmM) `PT`\
  Compara os dois modelos de mensageria e os casos de uso de cada um.
- 📄 [Qual é a diferença entre o Kafka e o RabbitMQ? (AWS)](https://aws.amazon.com/pt/compare/the-difference-between-rabbitmq-and-kafka/) `PT`\
  Leitura complementar. Diferenças de arquitetura e de tratamento das mensagens.

## 2. RabbitMQ

- 🎥 [Enviando mensagens ao RabbitMQ utilizando Java com Spring Boot](https://www.youtube.com/watch?v=nPeNYHATc_E) `PT`\
  API que publica mensagens em duas filas. É a parte 3 de uma série.
- 📄 [RabbitMQ tutorial: Hello World (Spring AMQP)](https://www.rabbitmq.com/tutorials/tutorial-one-spring-amqp) `EN`\
  Tutorial oficial com um produtor e um consumidor.
- 📄 [RabbitMQ tutorial: Routing (Spring AMQP)](https://www.rabbitmq.com/tutorials/tutorial-four-spring-amqp) `EN`\
  Bindings e direct exchange para escolher quais mensagens cada fila recebe.

## 3. Kafka

- 🎥 [Produzindo e consumindo mensagens com Kafka usando Spring Boot 3](https://www.youtube.com/watch?v=lU7IxE2ivis) `PT`\
  Produtor, consumidor e headers.
- 📄 [Testing Spring Boot Kafka Listener using Testcontainers](https://testcontainers.com/guides/testing-spring-boot-kafka-listener-using-testcontainers/) `EN`\
  Implementação e teste de um listener com Kafka real em container.

## 4. Avro e Schema Registry

- 📄 [Confluent Cloud Schema Registry and Spring Boot](https://developer.confluent.io/courses/spring/cloud-schema-registry/) `EN`\
  Aula do curso oficial da Confluent sobre Schema Registry com Spring Boot.
- 📄 [Avro Schema Serializer and Deserializer](https://docs.confluent.io/platform/current/schema-registry/fundamentals/serdes-develop/serdes-avro.html) `EN`\
  Referência oficial. O que é Avro e como configurar produtor e consumidor.

---

## Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `retry-dlq-lab` | Fila no RabbitMQ com novas tentativas, espera crescente e dead letter queue, além de um comando para reprocessar as mensagens. | 1 e 2 |
| `live-auction` | Leilão com lances no Kafka, particionados por item para garantir a ordem, e consumidores idempotentes. | 1 e 3 |
| `schema-evolution-lab` | Um evento em Avro que evolui em três versões, com testes de compatibilidade no Schema Registry e consumidores antigos ainda funcionando. | 3 e 4 |
| `fleet-tracker` | Rastreamento de veículos com posições em Avro no Kafka e alertas de velocidade enviados por filas do RabbitMQ. | 1 a 4 |
