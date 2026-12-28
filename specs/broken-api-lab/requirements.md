# Requisitos: broken-api-lab

Prioridades: `Must` (obrigatório na primeira versão), `Should` (importante, mas pode esperar) e `Could` (desejável). Os IDs não mudam nem são reaproveitados.

Cada critério de aceite tem um ID próprio (`RF-01.1`) e vira pelo menos um teste automatizado, que cita esse ID no nome ou na descrição.

Nos critérios, Ana e Bruno são titulares fictícios, cada um com as próprias contas. Os requisitos descrevem a versão corrigida; a vulnerável viola o RF-06 de propósito.

## Regras de negócio

| ID | Regra |
|----|-------|
| RN-01 | Cada conta pertence a exatamente um titular. |
| RN-02 | Só o titular pode consultar a conta e o extrato dela ou alterar o apelido. |
| RN-03 | Conhecer o ID de uma conta não dá direito de acesso a ela. |
| RN-04 | O titular é identificado apenas pelo token, nunca por um valor informado na URL, em cabeçalho próprio ou no corpo. |
| RN-05 | O apelido tem de 1 a 40 caracteres e não pode ter só espaços (proposta). |

## Requisitos funcionais

| ID | Requisito | Prioridade |
|----|-----------|------------|
| [RF-01](#rf-01) | O sistema deve aceitar apenas requisições com um JWT válido. | Must |
| [RF-02](#rf-02) | O sistema deve listar as contas do titular autenticado. | Must |
| [RF-03](#rf-03) | O sistema deve retornar os dados de uma conta a partir do ID. | Must |
| [RF-04](#rf-04) | O sistema deve retornar o extrato de uma conta. | Must |
| [RF-05](#rf-05) | O sistema deve permitir alterar o apelido de uma conta. | Must |
| [RF-06](#rf-06) | O sistema deve negar qualquer operação sobre a conta de outro titular. | Must |
| [RF-07](#rf-07) | O projeto deve oferecer um comando local que gera tokens de teste. | Should |

### RF-01

**Regras:** RN-04

- **RF-01.1:** **dado** um token válido de Ana, **quando** ela lista as contas, **então** a resposta é `200`.
- **RF-01.2:** **dado** que a requisição não tem token, **quando** qualquer rota de contas é chamada, **então** a resposta é `401`, sem dados de conta.
- **RF-01.3:** **dado** um token expirado há 5 minutos, **quando** ele é usado, **então** a resposta é `401`.
- **RF-01.4:** **dado** um token assinado com uma chave diferente da configurada, **quando** ele é usado, **então** a resposta é `401`.
- **RF-01.5:** **dado** um token emitido para outra audiência (`aud`), **quando** ele é usado, **então** a resposta é `401`.

### RF-02

**Regras:** RN-01, RN-04

- **RF-02.1:** **dado** que Ana tem duas contas e Bruno tem uma, **quando** Ana lista as contas, **então** recebe `200` com exatamente as duas contas dela.
- **RF-02.2:** **dado** um token válido de um titular sem contas, **quando** ele lista as contas, **então** recebe `200` com uma lista vazia.
- **RF-02.3:** **dado** o token de Ana e um parâmetro de URL com o identificador de Bruno, **quando** ela lista as contas, **então** recebe só as contas dela.

### RF-03

**Regras:** RN-02

- **RF-03.1:** **dada** uma conta de Ana, **quando** ela a consulta pelo ID, **então** recebe `200` com ID, apelido e saldo.
- **RF-03.2:** **dado** um UUID que não corresponde a nenhuma conta, **quando** Ana o consulta, **então** recebe `404`.
- **RF-03.3:** **dado** um ID que não é um UUID, **quando** Ana o consulta, **então** recebe `400`.

### RF-04

**Regras:** RN-02

- **RF-04.1:** **dada** uma conta de Ana com três lançamentos, **quando** ela consulta o extrato, **então** recebe `200` com os três, do mais recente ao mais antigo, cada um com data, descrição e valor.
- **RF-04.2:** **dada** uma conta de Ana sem lançamentos, **quando** ela consulta o extrato, **então** recebe `200` com uma lista vazia.
- **RF-04.3:** **dado** um UUID que não corresponde a nenhuma conta, **quando** Ana consulta o extrato, **então** recebe `404`.

### RF-05

**Regras:** RN-02, RN-05

- **RF-05.1:** **dada** uma conta de Ana, **quando** ela altera o apelido para "Reserva", **então** recebe `200`, e a consulta seguinte mostra "Reserva".
- **RF-05.2:** **dado** um apelido vazio, só com espaços ou com 41 caracteres, **quando** Ana tenta salvá-lo, **então** recebe `400`, e o apelido anterior é mantido.
- **RF-05.3:** **dado** um corpo que traz, além do apelido, outro titular e outro saldo, **quando** Ana o envia, **então** o titular e o saldo da conta não mudam.
- **RF-05.4:** **dado** um UUID que não corresponde a nenhuma conta, **quando** Ana tenta alterar o apelido, **então** recebe `404`.

### RF-06

**Regras:** RN-02, RN-03, RN-04

- **RF-06.1:** **dado** que Bruno conhece o ID de uma conta de Ana, **quando** ele a consulta com o próprio token, **então** recebe `404`, sem dados da conta.
- **RF-06.2:** **dado** que Bruno conhece o ID de uma conta de Ana, **quando** ele consulta o extrato, **então** recebe `404`, sem nenhum lançamento.
- **RF-06.3:** **dado** que Bruno conhece o ID de uma conta de Ana, **quando** ele tenta alterar o apelido, **então** recebe `404`, e Ana continua vendo o apelido anterior.
- **RF-06.4:** **dados** o ID de uma conta de Ana e um UUID inexistente, **quando** Bruno consulta os dois, **então** as respostas têm o mesmo status e o mesmo corpo, exceto por valores que repetem o ID pedido.

### RF-07

- **RF-07.1:** **dada** a chave privada local, **quando** o comando é executado para Ana, **então** a API aceita o token gerado e o associa a ela.
- **RF-07.2:** **dado** que a chave privada local não existe, **quando** o comando é executado, **então** ele termina com erro e informa como gerar a chave.

## Requisitos não funcionais

| ID | Categoria | Requisito e meta | Como verificar | Prioridade |
|----|-----------|------------------|----------------|------------|
| RNF-01 | Segurança | 100% das rotas que recebem o ID de uma conta têm um teste de acesso negado a outro titular (proposta). | Teste que compara as rotas registradas na aplicação com as cobertas pelos testes do RF-06 e falha se faltar alguma | Must |
| RNF-02 | Reprodutibilidade | Na tag `vulnerable`, um teste por operação do RF-06 prova que o ataque funciona. Na tag `fixed`, os mesmos ataques são negados. | Executar a suíte em cada tag; as duas execuções passam | Must |
| RNF-03 | Segurança | Nenhuma chave privada ou credencial no histórico do Git (proposta). | Gitleaks em todo o histórico, com zero ocorrências | Must |
| RNF-04 | Testabilidade | Em um clone novo, a suíte completa passa só com Java e Docker instalados (proposta). | `./mvnw verify` em um clone novo, sem configuração manual | Must |
| RNF-05 | Segurança | Por padrão, a API e o banco só aceitam conexões da própria máquina (proposta). | Com o ambiente no ar, conferir que as portas escutam só em `127.0.0.1` | Should |
