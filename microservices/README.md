# Microsserviços: trilha de estudos

Materiais de estudo sobre microsserviços com Spring Boot: gateway, resiliência e observabilidade.

## Ordem sugerida

Siga a ordem da tabela: o item 1 cobre os fundamentos; os itens 2 a 4, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Fundamentos de microsserviços](#1-fundamentos-de-microsserviços) | Fundamentos |
| 2 | [API Gateway e autenticação](#2-api-gateway-e-autenticação) | Implementação |
| 3 | [Resiliência](#3-resiliência) | Implementação |
| 4 | [Observabilidade](#4-observabilidade) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Fundamentos de microsserviços

- 📄 [Introdução aos microsserviços no Azure](https://learn.microsoft.com/pt-br/azure/service-fabric/service-fabric-overview-microservices) `PT`\
  Compara monólito e microsserviços e explica o que caracteriza um microsserviço.
- 📄 [Microservices Guide (Martin Fowler)](https://martinfowler.com/microservices/) `EN`\
  Leitura complementar. Quando usar microsserviços e quando evitá-los.

## 2. API Gateway e autenticação

- 🎥 [Microservices com Spring Boot, Spring Cloud, Keycloak e Docker (Part I)](https://www.youtube.com/watch?v=5RLv7CJbo-Y) `PT`\
  Palestra com demonstração de microsserviços e Keycloak como gestão de identidade.
  > **Nota:** é de 2020. Use-a pelos conceitos e siga a documentação oficial na configuração.
- 📄 [Spring Cloud Gateway](https://docs.spring.io/spring-cloud-gateway/reference/index.html) `EN`\
  Referência oficial, com as variantes WebFlux e Web MVC.

## 3. Resiliência

- 🎥 [Spring Boot 3: Circuit Breakers using Resilience4J](https://www.youtube.com/watch?v=3-ChrD3Zosg) `EN`\
  Uso de circuit breakers com Resilience4j.
  > **Nota:** o material usa uma versão anterior do Spring Boot. Se o seu projeto usar a 4, confira os nomes dos starters.
- 📄 [Resilience4j: Getting Started (Spring Boot)](https://resilience4j.readme.io/docs/getting-started-3) `EN`\
  Configuração, anotações, métodos de fallback e ordem dos aspectos.

## 4. Observabilidade

- 🎥 [Dashboard de métricas com Spring Boot Actuator, Prometheus e Grafana](https://www.youtube.com/watch?v=K_EI1SxVQ5Q) `PT`\
  Configuração passo a passo do monitoramento de uma aplicação Spring.
- 📄 [Observability with Spring Boot 3](https://spring.io/blog/2022/10/12/observability-with-spring-boot-3/) `EN`\
  Métricas, logs e traces com a Observation API do Micrometer.
  > **Nota:** o material usa uma versão anterior do Spring Boot. Se o seu projeto usar a 4, confira os nomes dos starters.

---

## Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `monolith-splitter` | Um monólito pequeno de biblioteca do qual se extrai um serviço por vez, com as decisões registradas em ADRs. | 1 |
| `chaos-lab` | Dois serviços com latência e falhas injetadas, comparando timeout, retry, circuit breaker e bulkhead sob carga. | 3 |
| `slo-dashboard` | Serviço com SLOs definidos, painel de latência e erros e um alerta que leva do gráfico ao trace da requisição. | 4 |
| `ticket-booking` | Venda de ingressos com gateway autenticado e serviços de eventos, reservas e pagamentos, usando saga com compensação quando o pagamento falha. | 1 a 4 |
