# Roadmap: broken-api-lab

Cada etapa funciona sozinha e só começa quando a anterior atende aos critérios de conclusão. Comece cada uma pelos testes de aceite: escreva-os, veja-os falhar e implemente até passarem.

As etapas 1 e 2 buscam a conta só pelo ID, sem conferir o titular. A falha é proposital e só é corrigida na etapa 4.

## Etapa 1: Consulta autenticada

**Entrega:** um titular com token válido lista as próprias contas e consulta uma delas\
**Requisitos:** RF-01, RF-02, RF-03, RNF-03, RNF-04, RNF-05

- [ ] Critérios de aceite dos requisitos `Must` da etapa com testes automatizados passando
- [ ] `./mvnw verify` passa em um clone novo, só com Java e Docker
- [ ] Gitleaks não encontra segredos no histórico
- [ ] A API e o banco escutam só em `127.0.0.1`

## Etapa 2: Extrato e apelido

**Entrega:** o titular consulta o extrato e altera o apelido da conta\
**Requisitos:** RF-04, RF-05

- [ ] Critérios de aceite dos requisitos `Must` da etapa com testes automatizados passando

## Etapa 3: Exploração da falha

**Entrega:** testes que provam que Bruno lê e altera dados de Ana, e a tag `vulnerable`\
**Requisitos:** RF-07, RNF-02

- [ ] Um teste de exploração passando para cada operação: conta, extrato e apelido
- [ ] Critérios de aceite do RF-07 com testes automatizados passando
- [ ] Ataque reproduzido à mão com um token gerado pelo comando, com os passos no README
- [ ] Tag `vulnerable` publicada, com a suíte passando nela

## Etapa 4: Correção

**Entrega:** nenhuma operação sobre a conta de outro titular funciona, e a tag `fixed`\
**Requisitos:** RF-06, RNF-01, RNF-02

- [ ] Critérios de aceite dos requisitos `Must` da etapa com testes automatizados passando
- [ ] Testes de exploração substituídos pelos do RF-06, com as mesmas requisições
- [ ] O teste do RNF-01 falha quando uma rota com `{accountId}` é criada sem teste de acesso negado
- [ ] Tag `fixed` publicada, e `git diff vulnerable fixed` mostra só a correção e seus testes
