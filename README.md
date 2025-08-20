# 🎨 Desafio Loomi - Frontend Protótipo

**Protótipo de interface web para integração com chatbot de recomendação de tintas e sistema de administração**

## 📋 Descrição

Este é um protótipo desenvolvido em **Streamlit** que serve como interface web para demonstrar a integração entre:

- 🤖 **Chatbot de Recomendação de Tintas** - Sistema inteligente para sugestões personalizadas
- 🛠️ **API de Administração** - Sistema CRUD para gerenciamento de tintas
- 👥 **Sistema de Usuários** - Autenticação e autorização

## 🏗️ Arquitetura

```mermaid
graph TB
    A[Frontend Streamlit] --> B[API Admin Django]
    A --> C[Chatbot API Node.js]
    B --> D[(PostgreSQL)]
    C --> E[(Base de Conhecimento)]
```

## ✨ Funcionalidades

### 🔐 Autenticação
- Login de usuários
- Cadastro de novos usuários
- Controle de sessão com JWT

### 🎨 Gerenciamento de Tintas
- Listagem de tintas cadastradas
- Cadastro de novas tintas com campos:
  - Nome e cor
  - Tipo de parede
  - Ambiente (Interno/Externo)
  - Acabamento e características
  - Linha de produto

### 💬 Chat Inteligente
- Interface conversacional
- Recomendações personalizadas
- Histórico de conversas
- Suporte a imagens

## 🔧 Pré-requisitos

Antes de executar este projeto, certifique-se de ter os seguintes serviços rodando:

### 1. 🤖 Chatbot API
```bash
git clone https://github.com/igorcenziai/desafio-loomi.git
cd desafio-loomi
docker-compose up -d
```
**Porta:** `3000`

### 2. 🛠️ API de Administração
```bash
git clone https://github.com/igorcenziai/desafio-loomi-admin-api.git
cd desafio-loomi-admin-api
docker-compose up -d
```
**Porta:** `8000`

### 3. 📋 Requisitos do Sistema
- Docker
- Docker Compose
- Git

## 🚀 Instalação e Execução

### 1. Clone o repositório
```bash
git clone https://github.com/igorcenziai/desafio-loomi-frontend-prototipo.git
cd desafio-loomi-frontend-prototipo
```

### 2. Execute com Docker Compose
```bash
docker-compose up -d
```

### 3. Acesse a aplicação
🌐 **Frontend Streamlit:** http://localhost:8501

## 🐳 Configuração Docker

### Variáveis de Ambiente
```yaml
environment:
  BASE_API: "http://backend:8000"      # API Django
  CHAT_API: "http://app:3000"          # Chatbot API
```

### Rede Docker
O projeto utiliza a rede `suvinil_network` compartilhada entre todos os serviços para comunicação inter-container.

## 📱 Como Usar

### 1. **Cadastro/Login**
- Acesse a aplicação em `http://localhost:8501`
- Crie uma conta ou faça login com credenciais existentes

### 2. **Gerenciar Tintas**
- Navegue para a seção "Tintas"
- Visualize tintas cadastradas
- Adicione novas tintas com todos os detalhes necessários

### 3. **Chat com IA**
- Acesse a seção "Chat"
- Faça perguntas sobre recomendações de tintas
- Veja o histórico de conversas
- Não há necessidade de login

## 🛠️ Tecnologias Utilizadas

- **[Streamlit](https://streamlit.io/)** - Framework para aplicações web em Python
- **[Requests](https://docs.python-requests.org/)** - Biblioteca para requisições HTTP
- **[Docker](https://www.docker.com/)** - Containerização
- **[Docker Compose](https://docs.docker.com/compose/)** - Orquestração de containers

## 📝 Estrutura do Projeto

```
desafio-loomi-frontend-prototipo/
├── app.py                 # Aplicação principal Streamlit
├── Dockerfile             # Configuração do container
├── docker-compose.yml     # Orquestração dos serviços
├── requirements.txt       # Dependências Python
└── README.md             # Documentação
```

## 🔗 APIs Integradas

### Django Admin API (`http://backend:8000`)
- `POST /login/` - Autenticação
- `POST /users/` - Cadastro de usuários
- `GET /tintas/` - Listar tintas
- `POST /tintas/` - Criar tinta

### Chatbot API (`http://app:3000`)
- `POST /chat/ask` - Enviar pergunta para o chatbot

## 📄 Licença

Este projeto é um protótipo desenvolvido para demonstração de conceitos e integração de sistemas.

## 👨‍💻 Desenvolvido por

**Igor Cenziai**

---

<div align="center">
  
**⭐ Se este projeto foi útil, considere dar uma estrela!**

</div>