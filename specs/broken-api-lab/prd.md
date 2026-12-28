# PRD: broken-api-lab

**Status:** rascunho · **Atualizado em:** 2026-12-28

## Problema

BOLA (*Broken Object Level Authorization*) é o primeiro item do [OWASP API Security Top 10 de 2023](https://api-security.owasp.org/editions/2023/pt-pt/0xa1-broken-object-level-authorization/): a API autentica o usuário, mas não confere se o objeto pedido pertence a ele. A falha passa despercebida porque a API funciona bem para o usuário legítimo, e testes que só cobrem o caminho feliz não a encontram.

Este laboratório reproduz a falha em uma API de contas, prova com testes que ela é explorável e a corrige.

## Objetivos

- Entender por que autenticação válida e ID difícil de adivinhar não substituem a autorização por objeto.
- Explorar a falha em leitura, em sub-recurso e em escrita, com testes automatizados.
- Corrigir a falha e impedir que ela volte sem que um teste quebre.
- Praticar a validação de JWT em uma API Spring Boot.

O projeto pratica as seções 1 e 2 da trilha [Segurança de APIs](../../README.md#segurança-de-apis). Da seção 2, cobre apenas JWT.

## Usuários

| Perfil | Necessidade |
|--------|-------------|
| Titular | Consultar as próprias contas e o extrato e alterar o apelido de uma conta. |
| Atacante | Titular com token válido que tenta acessar a conta de outro. Existe para os testes. |
| Estudante | Reproduzir o ataque, comparar as duas versões e entender a correção. |

## Escopo

### Dentro da primeira versão

- Autenticação por JWT (RF-01)
- Listagem das próprias contas (RF-02)
- Consulta de uma conta (RF-03)
- Extrato de uma conta (RF-04)
- Alteração do apelido de uma conta (RF-05)
- Bloqueio do acesso a contas de outros titulares (RF-06)
- Geração de tokens de teste (RF-07)
- Versão vulnerável preservada em uma tag do Git, com testes que exploram a falha (RNF-02)

### Fora do escopo

- Transferências e regras de saldo: exigem transações e não ajudam a demonstrar a falha.
- Servidor de autorização, login e cadastro: o foco é a autorização por objeto.
- mTLS e `client_credentials`: são o assunto do projeto `zero-trust-services`.
- Rate limit: é o assunto do projeto `credential-rate-limiter`.
- Contas conjuntas, gerentes e administradores: cada conta tem um único titular.
- Paginação do extrato: os dados fictícios são poucos.
- Interface gráfica e publicação em servidor: o laboratório roda só na máquina local.

## Métricas de sucesso

| Métrica | Meta | Como medir |
|---------|------|------------|
| Operações exploradas na versão vulnerável | 3 de 3 (conta, extrato e apelido) | Testes de exploração passando na tag `vulnerable` |
| Operações protegidas na versão corrigida | 3 de 3 | Testes de aceite do RF-06 passando na `main` |
| Rotas com ID de conta sem teste de acesso negado | 0 | Verificação do RNF-01 |

## Premissas

- O projeto usa Maven e Java 25. A versão do Spring Boot é a estável mais recente ao iniciar o código.
- Os IDs das contas são UUIDs, para mostrar que um ID difícil de adivinhar não corrige a falha.
- O acesso à conta de outro titular responde `404`, e não `403`, para não revelar que a conta existe.
- O apelido tem de 1 a 40 caracteres.
- A versão corrigida também recebe uma tag, `fixed`, para que a comparação entre as duas não mude com o tempo.
- Os dados iniciais têm pelo menos dois titulares fictícios, cada um com contas e lançamentos.

## Riscos

| Risco | Impacto | Mitigação |
|-------|---------|-----------|
| A versão vulnerável ser publicada em um servidor ou copiada como exemplo | Alto | Aviso no README, escuta só em `127.0.0.1` (RNF-05) e apenas dados fictícios |
| A chave privada de desenvolvimento ir para o repositório público | Médio | Chave gerada localmente, regra no `.gitignore` e verificação do RNF-03 |
| Corrigir só uma rota e deixar outra exposta | Alto | RF-06 cobre as três operações, e o RNF-01 detecta rotas novas sem teste |

## Questões em aberto

- Vale acrescentar, depois da primeira versão, uma conta com mais de um titular? Ela exigiria uma regra de acesso mais rica do que a comparação com um único dono.
