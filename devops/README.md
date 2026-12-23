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

## Repositórios

Meus repositórios em que os temas desta trilha aparecem na prática.

| Repositório | O que pratica | Seções |
|-------------|---------------|--------|
| [`auth-service`](https://github.com/JG-OLIVEIRA/auth-service) | Workflow que envia a imagem ao ECR com OIDC e faz o deploy na EC2 por SSH. | 1, 2 e 4 |
| [`auth-service-infra`](https://github.com/JG-OLIVEIRA/auth-service-infra) | EC2, security group e ECR em Terraform, com estado no S3 e workflow de plan, apply e destroy. | 2, 4 e 5 |
| [`popverse-platform`](https://github.com/JG-OLIVEIRA/popverse-platform) | Docker Compose com toda a infraestrutura e manifests de Kubernetes para um cluster kind. | 1 e 3 |
