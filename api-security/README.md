# Segurança de APIs: trilha de estudos

Materiais de estudo sobre segurança de APIs com Spring Boot.

## Ordem sugerida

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

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Segurança de APIs

- 🎥 [API SECURITY na prática: como encontrar vulnerabilidades com OWASP](https://www.youtube.com/watch?v=h-cl_VMWpmo) `PT`\
  BOLA, controle de acesso e má configuração. É a base para entender falhas de autorização em APIs.
- 📄 [API1:2023 Broken Object Level Authorization (OWASP)](https://api-security.owasp.org/editions/2023/pt-pt/0xa1-broken-object-level-authorization/) `PT`\
  Leitura complementar. Explica por que um identificador conhecido não é uma autorização e trata de logs que expõem identificadores.

## 2. OAuth2, JWT e mTLS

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

## 3. Rate limit

- 🎥 [Spring Boot Rate Limiting com Bucket4j e Redis](https://www.youtube.com/watch?v=7dVehIwAB-s) `EN`\
  Filtro, contador no Redis e resposta `429`.
- 🎥 [Distributed Rate Limiting em Spring Boot](https://www.youtube.com/watch?v=OWP2q5of_r4) `EN`\
  A mesma ideia, com limite por cliente.
  > **Nota:** o exemplo limita por IP. Adapte-o para limitar por credencial, trocando o IP pelo identificador da credencial.

## 4. Pix, QR Code e txid

- 🎥 [Reutilização de Location no QR Code dinâmico (Curso API Efí Pay)](https://www.youtube.com/watch?v=8YDNjUFxC4o) `PT`\
  Conceitos de location, cobrança e `txid`.
- 📄 [POST /cob da API Pix do Banco Central](https://skmtc.dev/bacen/apis/api-pix/docs/cob/post)\
  Leitura complementar. Unicidade do `txid` por CPF/CNPJ do recebedor e validação feita pelo PSP.

## 5. Segredos e configuração

- 🎥 [Manage Secrets using Azure Key Vault for Spring Boot Applications](https://www.youtube.com/watch?v=_Qjowx9wTQY) `EN`\
  Boas práticas para tirar segredos do código-fonte e usar o Key Vault.
- 🎥 [Azure Key Vault Secrets in AKS: CSI Driver + Workload Identity](https://www.youtube.com/watch?v=AQP6qN9sF8Q) `EN`\
  Gestão de segredos nos pods.

## 6. Logs, LGPD e correlação

- 📄 [Mascaramento de segredos em logs Spring Boot com filtro Logback](https://community.nasscom.in/communities/application/secure-spring-boot-logs-automatic-masking-passwords-api-keys-and-tokens) `EN`\
  Técnica de mascaramento.
- 📄 [Correlation IDs com Micrometer Tracing e OpenTelemetry](https://www.cloudspress.com/implementing-correlation-ids-in-spring-boot-for-distributed-tracing/) `EN`\
  Uso do `traceId` como ID de correlação e do `traceparent` entre serviços.

## 7. Kafka

- 🎥 [Produzindo e consumindo mensagens com Kafka usando Spring Boot 3](https://www.youtube.com/watch?v=lU7IxE2ivis) `PT`\
  Produtor, consumidor e headers.
- 🎥 [Descomplicando Kafka: produtor, tópico, consumidor e mensagem](https://www.youtube.com/watch?v=_2Ugawe9WAY) `PT`\
  Conceitos introdutórios de Kafka.

---

## Repositórios

Meus repositórios em que os temas desta trilha aparecem na prática.

| Repositório | O que pratica | Seções |
|-------------|---------------|--------|
| [`auth-service`](https://github.com/JG-OLIVEIRA/auth-service) | Cadastro e login com JWT, papéis de usuário e senhas com Argon2. | 2 |
| [`api-gateway`](https://github.com/JG-OLIVEIRA/api-gateway) | Validação no gateway dos tokens JWT emitidos pelo Keycloak. | 2 |
| [`currency-converter`](https://github.com/JG-OLIVEIRA/currency-converter) | Autenticação por chave de API no cabeçalho `X-API-Key`, com histórico por usuário. | 1 |
| [`order-service`](https://github.com/JG-OLIVEIRA/order-service) | Publicação de eventos de pedido no Kafka, com tracing. | 6 e 7 |
| [`notification-service`](https://github.com/JG-OLIVEIRA/notification-service) | Consumo dos eventos de pedido no Kafka, com tracing. | 6 e 7 |

---

## Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio e use sempre dados fictícios.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `broken-api-lab` | API de contas com uma falha de BOLA, um teste que a explora e a correção. | 1 e 2 |
| `safe-logging-starter` | Starter Spring Boot que mascara CPF, tokens e senhas e inclui o `traceId` em cada log. | 6 |
| `credential-rate-limiter` | Filtro com Bucket4j e Redis que limita por `client_id` e responde `429` com `Retry-After`. | 2 e 3 |
| `zero-trust-services` | Dois serviços que se comunicam com mTLS e `client_credentials`, com testes de certificado inválido, token expirado e escopo errado. | 2 e 5 |
| `mini-pix-psp` | PSP simulado com cobranças Pix, QR Code, `txid` único por recebedor e eventos no Kafka. | 1 a 7 |

### Etapas do `mini-pix-psp`

É o projeto principal, pois cobre a trilha inteira. Cada etapa já funciona sozinha:

1. **Cobranças:** `POST /cob` e `GET /cob/{txid}`, com PostgreSQL e `txid` único por recebedor.
2. **Autorização:** OAuth2 com JWT. O recebedor vem do token, e um teste prova que um cliente não lê a cobrança de outro.
3. **Proteção:** rate limit por credencial com Redis.
4. **Eventos:** o pagamento simulado publica `pix.recebido` no Kafka, e um consumidor idempotente envia o webhook ao recebedor.
5. **Observabilidade:** logs mascarados e o mesmo `traceId` da requisição HTTP até o consumidor.
6. **Endurecimento:** mTLS entre serviços e segredos fora do código.

---

## Leitura geral

- 📄 [API Security Best Practices (GeeksforGeeks)](https://www.geeksforgeeks.org/blogs/api-security-best-practices) `EN`
