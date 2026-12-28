# 0001: Usar Spring Boot com PostgreSQL e JWT de chave local

**Status:** aceita · **Data:** 2026-12-28

## Contexto

O laboratório precisa de uma API autenticada (RF-01) com contas persistidas (RF-02 a RF-05) e de testes que rodem em qualquer máquina com Java e Docker (RNF-04). O objetivo de estudo é a autorização por objeto, então a infraestrutura deve ser a menor possível sem deixar de ser realista.

## Decisão

- Spring Boot, com Spring Security como *resource server*, JPA e PostgreSQL.
- JWTs assinados com um par de chaves RSA de desenvolvimento. A API recebe apenas a chave pública, opção [prevista pelo Spring Security](https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/jwt.html).
- Testcontainers para o PostgreSQL dos testes.

## Alternativas consideradas

- **H2 no lugar do PostgreSQL:** dispensa o Docker, mas os testes rodariam em um banco diferente do usado pela aplicação.
- **Quarkus:** atende aos requisitos, mas se afasta da trilha de Segurança de APIs, que usa Spring Boot.
- **Keycloak:** é um servidor de autorização real, mas acrescenta um serviço e uma configuração que não ajudam a entender BOLA.
- **HTTP Basic:** é mais simples, mas não pratica a validação de tokens.

## Consequências

- A stack é próxima da prevista para o `mini-pix-psp`, o que permite reaproveitar o aprendizado.
- O foco fica na autorização, sem depender de um serviço de identidade.
- O Docker é obrigatório para rodar os testes.
- Emissão, renovação e revogação de tokens e rotação de chaves não são praticadas.
