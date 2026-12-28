# Arquitetura: <project-name>

Proposta inicial, a ser revista durante a implementação. As decisões e seus motivos ficam nos [ADRs](adr/).

## Visão geral

<Estilo adotado e o motivo em um parágrafo.>

```mermaid
flowchart LR
    user["Usuário"] --> app["Aplicação"]
    app --> db[("Banco de dados")]
```

## Componentes

| Componente | Responsabilidade | Requisitos |
|------------|------------------|------------|
| <Componente> | <Responsabilidade> | <RF-01> |

## Fluxo principal

<!-- The most important or most difficult flow, including what happens on failure. -->

```mermaid
sequenceDiagram
    participant U as Usuário
    participant A as Aplicação
    U->>A: Requisição
    A-->>U: Resposta
```

## Dados

<!-- Main entities, keys, relationships and sensitive data. Not a full schema. -->

| Entidade | Principais atributos | Observações |
|----------|----------------------|-------------|
| <Entidade> | <Atributos> | <Unicidade, retenção, dado sensível> |

## Como os requisitos não funcionais são atendidos

| Requisito | Abordagem |
|-----------|-----------|
| <RNF-01> | <Abordagem> |

## Estratégia de testes

<!-- Only the levels the project needs, with tools that fit the stack. Performance and security tests come from the "Como verificar" column of the RNF. -->

| Nível | O que cobre | Ferramenta |
|-------|-------------|------------|
| Unidade | <Regras de negócio, sem infraestrutura> | <Ferramenta> |
| Integração | <Banco, mensageria e APIs externas simuladas> | <Ferramenta> |
| Aceite | Critérios dos [requisitos](requirements.md), pela interface pública do sistema | <Ferramenta> |
