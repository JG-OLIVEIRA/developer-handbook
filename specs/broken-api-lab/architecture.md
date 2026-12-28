# Arquitetura: broken-api-lab

Proposta inicial, a ser revista durante a implementação. As decisões e seus motivos ficam nos [ADRs](adr/).

## Visão geral

Uma única aplicação Spring Boot em camadas (web, serviço e persistência), com PostgreSQL. O domínio é pequeno, e uma estrutura simples deixa a falha e a correção fáceis de localizar. A aplicação só valida tokens: não há servidor de autorização.

```mermaid
flowchart LR
    holder["Titular ou atacante"] -->|"HTTP + JWT"| api["API de contas"]
    api --> db[("PostgreSQL")]
    cli["Gerador de tokens local"] -.->|"JWT assinado"| holder
    key["Chave pública"] -.-> api
```

## Rotas

| Rota | Requisito | Recebe ID de conta |
|------|-----------|--------------------|
| `GET /accounts` | RF-02 | Não |
| `GET /accounts/{accountId}` | RF-03 | Sim |
| `GET /accounts/{accountId}/transactions` | RF-04 | Sim |
| `PATCH /accounts/{accountId}` | RF-05 | Sim |

## Componentes

| Componente | Responsabilidade | Requisitos |
|------------|------------------|------------|
| Configuração de segurança | Valida assinatura, expiração e audiência do JWT e expõe o `sub` como titular. | RF-01 |
| Camada web | Traduz HTTP, valida a entrada e só lê do corpo os campos permitidos. | RF-02 a RF-05 |
| Serviço de contas | Executa as operações para um titular. É onde a versão corrigida exige a posse da conta. | RF-02 a RF-06 |
| Persistência | Consultas de contas e lançamentos. | RF-02 a RF-06 |
| Migrações | Criam o esquema e os titulares, contas e lançamentos fictícios. | RNF-04 |
| Gerador de tokens | Comando de desenvolvimento, fora da API em execução. | RF-07 |

## Fluxo principal

Bruno usa um token válido para pedir uma conta de Ana. Nas duas versões a autenticação funciona; a diferença está na consulta.

```mermaid
sequenceDiagram
    participant B as Bruno
    participant A as API
    participant D as PostgreSQL
    B->>A: GET /accounts/{conta de Ana} com o token de Bruno
    A->>A: Valida o JWT (sub = Bruno)
    alt Tag vulnerable
        A->>D: Busca a conta pelo ID
        D-->>A: Conta de Ana
        A-->>B: 200 com os dados de Ana
    else Versão corrigida
        A->>D: Busca a conta pelo ID e pelo titular Bruno
        D-->>A: Nenhum resultado
        A-->>B: 404
    end
```

A correção proposta inclui o titular na própria consulta. Assim, a conta de outro e a conta inexistente seguem o mesmo caminho, o que atende ao RF-06.4. O extrato e a alteração do apelido passam pela mesma verificação antes de qualquer outra ação sobre a conta.

O OWASP alerta que comparar o ID do usuário no token com um ID recebido na requisição [não basta](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/) para resolver BOLA. Aqui o `sub` é comparado com o dono registrado no banco, não com um valor enviado pelo cliente (RN-04).

A resposta `404` no lugar de `403` é prevista na [RFC 9110, seção 15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4) para esconder a existência de um recurso proibido.

## Dados

| Entidade | Principais atributos | Observações |
|----------|----------------------|-------------|
| Conta | `id`, `owner_id`, `nickname`, `balance` | `id` é UUID. `owner_id` corresponde ao `sub` do token e nunca é nulo. Saldo em tipo decimal exato. |
| Lançamento | `id`, `account_id`, `occurred_at`, `description`, `amount` | Pertence a uma conta. Somente leitura pela API. |

Não há tabela de usuários: o titular existe apenas como `sub` do token e dono das contas. Todos os dados são fictícios.

## Como os requisitos não funcionais são atendidos

| Requisito | Abordagem |
|-----------|-----------|
| RNF-01 | Um teste lê as rotas registradas no Spring MVC, filtra as que têm `{accountId}` e as compara com os casos de acesso negado. |
| RNF-02 | Tags `vulnerable` e `fixed`, conforme o [ADR 0002](adr/0002-vulnerable-version-in-git-tag.md). |
| RNF-03 | O par de chaves de desenvolvimento é gerado localmente e ignorado pelo Git. Os testes geram o próprio par em memória. |
| RNF-04 | Maven Wrapper no repositório e PostgreSQL iniciado pelo Testcontainers. |
| RNF-05 | Endereço de escuta da API e porta do banco no Docker Compose limitados a `127.0.0.1`. |

## Estratégia de testes

| Nível | O que cobre | Ferramenta |
|-------|-------------|------------|
| Unidade | Validação do apelido (RN-05) | JUnit e AssertJ |
| Integração | Consultas por conta e titular em um PostgreSQL real | Spring Boot Test e Testcontainers |
| Aceite | Critérios dos [requisitos](requirements.md), por HTTP e com tokens assinados de verdade | Spring Boot Test, cliente HTTP de teste e Testcontainers |
| Exploração | Os ataques do RF-06, que funcionam na tag `vulnerable` | Mesmas ferramentas do nível de aceite |

Os testes de aceite usam JWTs assinados, e não um usuário simulado, para que a validação do RF-01 também seja exercitada. O validador de tempo do Spring Security tolera uma pequena diferença de relógio; por isso o RF-01.3 usa um token expirado há 5 minutos.
