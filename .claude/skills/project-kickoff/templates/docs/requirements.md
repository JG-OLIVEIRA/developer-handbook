# Requisitos: <project-name>

Prioridades: `Must` (obrigatório na primeira versão), `Should` (importante, mas pode esperar) e `Could` (desejável). Os IDs não mudam nem são reaproveitados.

Cada critério de aceite tem um ID próprio (`RF-01.1`) e vira pelo menos um teste automatizado, que cita esse ID no nome ou na descrição.

## Regras de negócio

<!-- Optional. Rules of the domain that hold regardless of the system. -->

| ID | Regra |
|----|-------|
| RN-01 | <Regra> |

## Requisitos funcionais

| ID | Requisito | Prioridade |
|----|-----------|------------|
| [RF-01](#rf-01) | <O sistema deve...> | Must |

### RF-01

**Regras:** RN-01

- **RF-01.1:** **dado** <contexto>, **quando** <ação>, **então** <resultado observável>.
- **RF-01.2:** **dado** <contexto de falha>, **quando** <ação>, **então** <erro esperado>.

## Requisitos não funcionais

<!-- Only the categories that matter: performance, availability, security, privacy, observability, scalability, testability, maintainability. -->

| ID | Categoria | Requisito e meta | Como verificar | Prioridade |
|----|-----------|------------------|----------------|------------|
| RNF-01 | <Desempenho> | <Meta mensurável> | <Teste ou ferramenta> | Must |
