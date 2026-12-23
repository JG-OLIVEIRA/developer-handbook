# DevOps: trilha de estudos

Materiais de estudo sobre containers, CI/CD, Kubernetes e infraestrutura como código na AWS.

## Ordem sugerida

Siga a ordem da tabela: os itens 1 e 2 cobrem os fundamentos; os itens 3 a 5, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Docker e Docker Compose](#1-docker-e-docker-compose) | Fundamentos |
| 2 | [GitHub Actions](#2-github-actions) | Fundamentos |
| 3 | [Kubernetes](#3-kubernetes) | Implementação |
| 4 | [AWS com GitHub Actions](#4-aws-com-github-actions) | Implementação |
| 5 | [Terraform](#5-terraform) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Docker e Docker Compose

- 🎥 [Docker do zero: containers, deploy e configuração na prática](https://www.youtube.com/watch?v=j9JDkrmil2A) `PT`\
  Criação de um Dockerfile, uso do Docker Compose e deploy.
- 📄 [Run a multi-container app with Compose](https://docs.docker.com/learn/content/run-a-multi-container-app-with-compose/) `EN`\
  Tutorial oficial. Conecta containers à mão e depois descreve tudo no `compose.yaml`.

## 2. GitHub Actions

- 📄 [Understanding GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions) `EN`\
  Workflows, jobs, steps e runners.
- 🎥 [CI e CD utilizando GitHub Actions e Kubernetes](https://www.youtube.com/watch?v=kfCe8TmOmxI) `PT`\
  Live longa que monta uma esteira com deploy em um cluster Kubernetes.
  > **Nota:** é de 2020. As versões das actions mudaram.

## 3. Kubernetes

- 📄 [Deployments (Kubernetes)](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) `EN`\
  Criação, atualização, rollback e escala de um Deployment.
- 📄 [Service (Kubernetes)](https://kubernetes.io/docs/concepts/services-networking/service/) `EN`\
  Como expor Pods na rede e os tipos de Service.
- 📄 [kind: Quick Start](https://kind.sigs.k8s.io/docs/user/quick-start/) `EN`\
  Criação de um cluster local e carregamento de imagens nele.

## 4. AWS com GitHub Actions

- 📄 [Moving an image through its lifecycle in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/getting-started-cli.html) `EN`\
  Criação do repositório, autenticação, push e pull de uma imagem.
- 📄 [Configurando o OpenID Connect no Amazon Web Services](https://docs.github.com/pt/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws) `PT`\
  Autenticação do workflow na AWS sem guardar chaves de acesso.

## 5. Terraform

- 📄 [Get Started: AWS (Terraform)](https://developer.hashicorp.com/terraform/tutorials/aws-get-started) `EN`\
  Série oficial que cria, altera e destrói infraestrutura na AWS.
- 🎥 [GitHub Actions: Configure OIDC Authentication for AWS and Terraform](https://www.youtube.com/watch?v=USIVWqXVv_U) `EN`\
  Terraform autenticado na AWS por OIDC dentro do GitHub Actions.

---

## Projetos práticos

Projetos para aplicar a trilha, do mais simples ao mais completo. Crie cada um em um repositório próprio.

| Projeto | O que construir | Seções |
|---------|-----------------|--------|
| `tiny-image-lab` | Uma mesma API empacotada de três formas, comparando tamanho e tempo de build, com multi-stage, usuário sem root e healthcheck. | 1 |
| `reusable-pipelines` | Workflows reutilizáveis de build, testes e análise de vulnerabilidades da imagem, consumidos por outro repositório. | 1 e 2 |
| `zero-downtime-k8s` | Aplicação com probes, limites de recursos, autoscaling e rolling update, com um teste de carga que prova que nenhuma requisição falha no deploy. | 1 e 3 |
| `preview-environments` | Ambiente temporário na AWS para cada pull request, criado com Terraform e destruído quando o PR é fechado. | 1, 2, 4 e 5 |
