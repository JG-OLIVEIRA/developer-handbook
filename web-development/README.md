# Desenvolvimento web: trilha de estudos

Materiais de estudo sobre desenvolvimento web, do JavaScript puro ao Next.js com Supabase.

## Ordem sugerida

Siga a ordem da tabela: os itens 1 e 2 cobrem os fundamentos; os itens 3 e 4, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [JavaScript no navegador](#1-javascript-no-navegador) | Fundamentos |
| 2 | [TypeScript](#2-typescript) | Fundamentos |
| 3 | [Next.js](#3-nextjs) | Implementação |
| 4 | [Supabase](#4-supabase) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. JavaScript no navegador

- 🎥 [Como criar o jogo da cobrinha com JavaScript e HTML](https://www.youtube.com/watch?v=LyWSsZktVOg) `PT`\
  Configuração do canvas e lógica do jogo, passo a passo.
- 📄 [Usando a API Web Storage](https://developer.mozilla.org/pt-BR/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API) `PT`\
  Como guardar dados no `localStorage` e verificar se ele está disponível.

## 2. TypeScript

- 🎥 [Introdução ao TypeScript para iniciantes](https://www.youtube.com/watch?v=HMjXHypKF0o) `PT`\
  Instalação, `tsconfig.json` e primeiros tipos.
- 📄 [TypeScript para programadores JavaScript](https://www.typescriptlang.org/pt/docs/handbook/typescript-in-5-minutes.html) `PT`\
  Inferência, composição de tipos e tipagem estrutural.

## 3. Next.js

- 📄 [Next.js Learn: App Router](https://nextjs.org/learn/dashboard-app) `EN`\
  Curso oficial que constrói um dashboard completo.
  > **Nota:** pressupõe conhecimento básico de React.
- 📄 [Server Actions and Mutations](https://nextjs.org/docs/app/guides/server-actions) `EN`\
  Funcionamento, segurança e atualização de cache das Server Actions.

## 4. Supabase

- 📄 [Build a Next.js user management app](https://supabase.com/docs/guides/getting-started/tutorials/with-nextjs) `EN`\
  Tutorial oficial com sessão em cookies, cadastro, login e página de conta.
- 📄 [Auth (Supabase)](https://supabase.com/docs/guides/auth) `EN`\
  Visão geral da autenticação e dos métodos de login.

---

## Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `markdown-notes` | Bloco de notas com visualização de Markdown ao vivo, busca e dados no `localStorage`, sem framework. | 1 |
| `typed-form-kit` | Biblioteca pequena de validação de formulários em TypeScript, em que o tipo dos dados é inferido das regras. | 1 e 2 |
| `dev-blog` | Blog em Next.js com páginas estáticas, rotas dinâmicas, busca e metadados para SEO. | 2 e 3 |
| `shared-expenses` | Divisão de despesas entre grupos em Next.js e Supabase, com convites, atualização em tempo real e acesso restrito aos membros por row level security. | 1 a 4 |
