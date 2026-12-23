# Arquitetura de software: trilha de estudos

Materiais de estudo sobre estilos de arquitetura, modelagem de domínio e organização do código, com exemplos em Java e Spring Boot.

## Ordem sugerida

Siga a ordem da tabela: os itens 1 a 4 cobrem os fundamentos; os itens 5 a 8, a implementação. Para se aprofundar em microsserviços, siga depois para a [trilha de microsserviços](../microservices/README.md).

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Estilos de arquitetura](#1-estilos-de-arquitetura) | Fundamentos |
| 2 | [Decisões e diagramas](#2-decisões-e-diagramas) | Fundamentos |
| 3 | [Domain-Driven Design](#3-domain-driven-design) | Fundamentos |
| 4 | [Arquitetura hexagonal e limpa](#4-arquitetura-hexagonal-e-limpa) | Fundamentos |
| 5 | [Arquitetura hexagonal com Spring Boot](#5-arquitetura-hexagonal-com-spring-boot) | Implementação |
| 6 | [Monólito modular](#6-monólito-modular) | Implementação |
| 7 | [Eventos e CQRS](#7-eventos-e-cqrs) | Implementação |
| 8 | [Testes de arquitetura com ArchUnit](#8-testes-de-arquitetura-com-archunit) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Estilos de arquitetura

- 📄 [Estilos de arquitetura (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/guide/architecture-styles/) `PT`\
  Compara N camadas, microsserviços, eventos e outros estilos, com benefícios e desafios.
- 📄 [Software Architecture Guide (Martin Fowler)](https://martinfowler.com/architecture/) `EN`\
  Leitura complementar. O que é arquitetura, por que ela importa e índice de artigos sobre o tema.

## 2. Decisões e diagramas

- 📄 [Processo de ADR (AWS)](https://docs.aws.amazon.com/pt_br/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) `PT`\
  O que registrar em uma decisão de arquitetura e como adotar e revisar cada registro.
- 📄 [The C4 model for visualising software architecture](https://c4model.com/) `EN`\
  Site oficial do modelo C4, que descreve a arquitetura em níveis: contexto, containers, componentes e código.

## 3. Domain-Driven Design

- 🎥 [DDD: o que é e como utilizar o Domain-Driven Design](https://www.youtube.com/watch?v=Lw3bDBVjZMo) `PT`\
  Introdução curta aos objetivos do DDD e à modelagem estratégica e tática.
- 📄 [Bounded Context (Martin Fowler)](https://martinfowler.com/bliki/BoundedContext.html) `EN`\
  Por que dividir um domínio grande em contextos com modelos próprios.

## 4. Arquitetura hexagonal e limpa

- 🎥 [Arquitetura Hexagonal na Prática: arquitetura com Java e Spring Boot](https://www.youtube.com/watch?v=UKSj5VJEzps) `PT`\
  Regra de negócio no núcleo e interações externas em adaptadores.
- 📄 [Uma breve introdução à arquitetura limpa](https://www.freecodecamp.org/portuguese/news/uma-breve-introducao-a-arquitetura-limpa/) `PT`\
  Conceito em tópicos, representações visuais e código de exemplo.
- 🎥 [Clean architecture: Provavelmente você não quer isso](https://www.youtube.com/watch?v=SQfpiDlYd0g) `PT`\
  Contraponto. O custo de desacoplar tudo pensando em trocas de tecnologia que talvez não aconteçam.

## 5. Arquitetura hexagonal com Spring Boot

- 🎥 [Arquitetura hexagonal na prática com Spring Boot](https://www.youtube.com/watch?v=1PMCPgRIqNE) `PT`\
  Análise da implementação de um microsserviço com portas e adaptadores.
- 📄 [Repositório arquitetura-hexagonal](https://github.com/monicaribeiro/arquitetura-hexagonal) `EN`\
  Projeto de exemplo para comparar a organização dos pacotes.

## 6. Monólito modular

- 🎥 [Monólito x microsserviços? O custo real de separar](https://www.youtube.com/watch?v=jdmN2ASi31k) `PT`\
  Compara monólito, monólito modular e microsserviços, com medições e casos reais.
- 📄 [Fundamentals (Spring Modulith)](https://docs.spring.io/spring-modulith/reference/fundamentals.html) `EN`\
  Referência oficial. Como definir módulos, suas APIs e as dependências permitidas em uma aplicação Spring Boot.

## 7. Eventos e CQRS

- 🎥 [Arquitetura Orientada a Eventos: o guia completo](https://www.youtube.com/watch?v=8xFBQc1A4B8) `PT`\
  Serviços que reagem a eventos de forma independente, com um exemplo de pedidos.
- 📄 [Padrão CQRS (Azure Architecture Center)](https://learn.microsoft.com/pt-br/azure/architecture/patterns/cqrs) `PT`\
  Separação dos modelos de leitura e gravação, quando usar e como combinar com event sourcing.
- 📄 [What do you mean by “Event-Driven”? (Martin Fowler)](https://martinfowler.com/articles/201701-event-driven.html) `EN`\
  Leitura complementar. Diferencia notificação, transferência de estado por eventos, event sourcing e CQRS.

## 8. Testes de arquitetura com ArchUnit

- 🎥 [Documentando e testando sua arquitetura Java com ArchUnit](https://www.youtube.com/watch?v=KWN6LbLg6LQ) `PT`\
  Palestra sobre testes que documentam e protegem a arquitetura.
- 📄 [ArchUnit User Guide](https://www.archunit.org/userguide/html/000_Index.html) `EN`\
  Referência oficial. O que verificar e como escrever as regras.

---

## Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `architecture-katas` | Três sistemas fictícios descritos com diagramas C4 e ADRs que comparam pelo menos dois estilos para cada um, sem escrever código. | 1 e 2 |
| `parking-lot-core` | Domínio de um estacionamento, com vagas, tarifas e tempo de permanência, usado por linha de comando e testado sem framework. | 3 e 4 |
| `swappable-notifier` | Serviço de notificações com uma porta de saída e adaptadores de email, webhook e memória, trocados por configuração. | 4 e 5 |
| `layered-to-hexagonal` | Uma API em camadas refatorada em passos pequenos para portas e adaptadores, com regras de ArchUnit que passam a valer a cada passo. | 4, 5 e 8 |
| `loan-approval` | Análise de empréstimos com entrada por REST e por arquivo CSV, dois adaptadores de persistência e regras de ArchUnit no build. | 3 a 5 e 8 |
| `cqrs-bank-statement` | Conta bancária com modelo de escrita separado do extrato, que é atualizado por eventos e pode ser reconstruído do zero. | 3 e 7 |
| `modular-marketplace` | Marketplace em um único deploy, com módulos de catálogo, pedidos e pagamentos que só se comunicam por APIs e eventos, limites verificados por testes e decisões em ADRs. | 1 a 8 |
