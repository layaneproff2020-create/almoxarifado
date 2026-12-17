# 📦 Sistema de Almoxarifado IFPI

Sistema web de gerenciamento de almoxarifado desenvolvido com **Django** para o **Instituto Federal do Piauí (IFPI)**. O sistema controla materiais, solicitações, movimentações de entrada e saída e diferencia os perfis de **Gerente** e **Solicitante**.

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-6.1-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Render-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Deploy](https://img.shields.io/badge/Deploy-Render-46E3B7?logo=render&logoColor=white)](https://render.com/)
[![Licença](https://img.shields.io/badge/Licença-Acadêmica-lightgrey)](#-licença)

---

## 📋 Sumário

- [Sobre o projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Arquitetura](#-arquitetura)
- [Tecnologias](#-tecnologias)
- [Estrutura do projeto](#-estrutura-do-projeto)
- [Modelos de dados](#-modelos-de-dados)
- [Fluxo de autenticação](#-fluxo-de-autenticação)
- [Como rodar localmente](#-como-rodar-localmente)
- [Variáveis de ambiente](#-variáveis-de-ambiente)
- [Deploy no Render](#-deploy-no-render)
- [Segurança](#-segurança)
- [Limitações do plano gratuito](#-limitações-do-plano-gratuito)
- [Melhorias futuras](#-melhorias-futuras)
- [Autores](#-autores)
- [Licença](#-licença)

---

## 🎯 Sobre o projeto

O **Sistema de Almoxarifado IFPI** foi desenvolvido para automatizar o controle de materiais de um almoxarifado institucional. A aplicação permite que:

- **Solicitantes** consultem o catálogo de materiais e criem pedidos.
- **Gerentes** acompanhem pedidos pendentes, atendam solicitações e gerenciem o estoque.
- O sistema registre **todo o histórico de movimentações** (entradas e saídas), garantindo rastreabilidade.

O projeto segue o padrão **MVT (Model-View-Template)** do Django e foi implantado em produção no **Render**, com banco **PostgreSQL** e arquivos estáticos servidos pelo **WhiteNoise**.

---

## ✨ Funcionalidades

### Autenticação e perfis
- Login com redirecionamento inteligente por perfil (`CustomLoginView`):
  - **Gerente** → tela de **Pedidos Pendentes**
  - **Solicitante** → tela de **Catálogo**
- Controle de acesso com decorators:
  - `@login_required` — exige usuário autenticado
  - `@gerente_required` — restringe views administrativas a gerentes

### Gestão de materiais
- Cadastro de materiais com **nome, código, setor e saldo atual**
- Listagem e edição de materiais
- Controle de saldo atualizado automaticamente a cada movimentação

### Solicitações
- Criação de solicitações vinculadas ao usuário logado
- Status da solicitação: **Pendente** → **Atendida** (ou **Recusada**)
- Atendimento seguro: subtração do saldo + mudança de status em uma única operação

### Movimentações
- Registro de **entradas** e **saídas** de materiais
- Histórico completo para auditoria e rastreabilidade

### Interface
- Templates Django com herança (`base.html` + `{% extends %}`)
- Menu de navegação e cabeçalho padronizados
- Formulários gerados automaticamente com `ModelForm` (validação automática de campos vazios, números negativos etc.)
- Telas identificadas no repositório: `base.html`, `catalogo.html`, `login.html`, `materiais.html`, `material_form.html`, `meus_pedidos.html`, `pedidos_pendentes.html`, `entrada_form.html`, `recusar_form.html`, `solicitante_form.html`, `solicitantes.html`, `solicitar.html`

---

## 🏗️ Arquitetura

O projeto utiliza o padrão **MVT (Model-View-Template)** do Django:
