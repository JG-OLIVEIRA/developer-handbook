# Arquitetura hexagonal: trilha de estudos

Materiais de estudo sobre portas e adaptadores em aplicações Java com Spring Boot.

## Ordem sugerida

Siga a ordem da tabela: o item 1 cobre os fundamentos; os itens 2 e 3, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Portas e adaptadores](#1-portas-e-adaptadores) | Fundamentos |
| 2 | [Implementação com Spring Boot](#2-implementação-com-spring-boot) | Implementação |
| 3 | [Testes de arquitetura com ArchUnit](#3-testes-de-arquitetura-com-archunit) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Portas e adaptadores

- 🎥 [Arquitetura Hexagonal na Prática: arquitetura com Java e Spring Boot](https://www.youtube.com/watch?v=UKSj5VJEzps) `PT`\
  Regra de negócio no núcleo e interações externas em adaptadores.

## 2. Implementação com Spring Boot

- 🎥 [Arquitetura hexagonal na prática com Spring Boot](https://www.youtube.com/watch?v=1PMCPgRIqNE) `PT`\
  Análise da implementação de um microsserviço com portas e adaptadores.
- 📄 [Repositório arquitetura-hexagonal](https://github.com/monicaribeiro/arquitetura-hexagonal) `EN`\
  Projeto de exemplo para comparar a organização dos pacotes.

## 3. Testes de arquitetura com ArchUnit

- 🎥 [Documentando e testando sua arquitetura Java com ArchUnit](https://www.youtube.com/watch?v=KWN6LbLg6LQ) `PT`\
  Palestra sobre testes que documentam e protegem a arquitetura.
- 📄 [ArchUnit User Guide](https://www.archunit.org/userguide/html/000_Index.html) `EN`\
  Referência oficial. O que verificar e como escrever as regras.

---

## Repositórios

Meus repositórios em que os temas desta trilha aparecem na prática.

| Repositório | O que pratica | Seções |
|-------------|---------------|--------|
| [`online-book-store`](https://github.com/JG-OLIVEIRA/online-book-store) | Livraria com `domain` e `application` sem dependência de Spring ou JPA, portas e adaptadores de entrada e saída. | 1 e 2 |
