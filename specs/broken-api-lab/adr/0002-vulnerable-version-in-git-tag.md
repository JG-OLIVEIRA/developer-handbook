# 0002: Manter a versão vulnerável em uma tag do Git

**Status:** aceita · **Data:** 2026-12-28

## Contexto

O estudante precisa executar a versão com a falha e a corrigida e comparar as duas (RNF-02). O repositório é público, e o código da `main` pode ser copiado como exemplo.

## Decisão

A falha existe na tag `vulnerable`, e a `main` termina corrigida. Na tag, os testes de exploração afirmam que o ataque funciona. Na correção, eles dão lugar aos testes do RF-06, que fazem as mesmas requisições e esperam `404`.

A versão corrigida recebe a tag `fixed` (proposta), para que `git diff vulnerable fixed` continue mostrando só a correção depois de mudanças futuras na `main`.

## Alternativas consideradas

- **Perfis do Spring:** permitem alternar entre as versões sem trocar de commit, mas mantêm código vulnerável na `main`, que pode ser ativado por engano.
- **Endpoints separados:** facilitam a demonstração lado a lado, mas duplicam código e deixam uma rota insegura sempre exposta.

## Consequências

- A `main` corrigida não tem caminho inseguro, e a correção aparece em um diff pequeno.
- A suíte passa nas duas tags, porque cada uma testa o comportamento que tem.
- Comparar as versões em execução exige trocar de tag.
- Até a etapa de correção, a própria `main` é vulnerável, e o README precisa avisar.
- Entre as duas tags só devem entrar mudanças da correção e dos seus testes.
