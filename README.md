# 🤖 ChatIABot

Um bot Discord profissional de Inteligência Artificial que pode ser ativado ou desativado em canais específicos. Desenvolvido com Python, arquitetura limpa e modular, pronto para portfólio.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Discord.py](https://img.shields.io/badge/discord.py-2.3.2+-7289da.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Comandos](#-comandos)
- [Instalação](#-instalação)
- [Configuração](#-configuração)
- [Uso](#-uso)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Arquitetura](#-arquitetura)
- [Roadmap](#-roadmap)
- [Contribuindo](#-contribuindo)
- [Licença](#-licença)
- [Autor](#-autor)

## 🎯 Sobre o Projeto

O **ChatIABot** é um bot Discord inteligente que permite ativar Inteligência Artificial em canais específicos do servidor. Quando ativo, o bot responde automaticamente às mensagens dos usuários usando IA, mantendo contexto separado por canal e permitindo personalização completa.

### Diferenciais

- ✅ **IA por canal**: Cada canal tem seu próprio contexto e histórico
- ✅ **Ativação seletiva**: Controle total sobre onde a IA está ativa
- ✅ **Arquitetura limpa**: Código modular e fácil de estender
- ✅ **Persistência**: Histórico e configurações salvos em banco de dados
- ✅ **Extensível**: Fácil adicionar novos provedores de IA
- ✅ **Profissional**: Código pronto para portfólio e open-source

## ✨ Funcionalidades

- 🤖 Respostas automáticas com IA em canais ativados
- 📝 Histórico de conversa separado por canal
- ⚙️ Prompt personalizável por canal
- 🗑️ Limpeza de histórico quando necessário
- 📊 Listagem de canais ativos
- 🔍 Verificação de status por canal
- 🚫 Ignora mensagens de bots automaticamente
- ⏱️ Timeout e tratamento de erros robusto

## 🎮 Comandos

Todos os comandos são **slash commands** (comandos com `/`):

### `/chatia add <canal>`
Ativa a IA no canal selecionado. A partir deste momento, o bot responderá automaticamente às mensagens neste canal.

**Exemplo:**
```
/chatia add canal:#geral
```

### `/chatia remove <canal>`
Remove a IA do canal selecionado. O bot deixará de responder neste canal, mas o histórico será preservado.

**Exemplo:**
```
/chatia remove canal:#geral
```

### `/chatia list`
Lista todos os canais onde a IA está ativa no servidor.

**Exemplo:**
```
/chatia list
```

### `/chatia status <canal>`
Mostra se a IA está ativa ou não no canal especificado.

**Exemplo:**
```
/chatia status canal:#geral
```

### `/chatia set-prompt <canal> <texto>`
Define um prompt personalizado (personalidade) para a IA no canal. Útil para criar diferentes "personas" em diferentes canais.

**Exemplo:**
```
/chatia set-prompt canal:#suporte texto:Você é um assistente de suporte técnico profissional e prestativo.
```

### `/chatia clear <canal>`
Limpa o histórico de conversa do canal, mantendo a IA ativa.

**Exemplo:**
```
/chatia clear canal:#geral
```

## 🚀 Instalação

### Pré-requisitos

- Python 3.10 ou superior
- Conta Discord com bot criado
- Chave de API de IA (OpenAI ou compatível)

### Passo a Passo

1. **Clone o repositório:**
```bash
git clone https://github.com/theuswq/chatiabot.git
cd chatiabot
```

2. **Crie um ambiente virtual:**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

4. **Configure as variáveis de ambiente:**
Crie um arquivo `.env` na raiz do projeto (veja a seção [Configuração](#-configuração))

5. **Execute o bot:**
```bash
python main.py
```

## ⚙️ Configuração

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
# Discord Bot Token (obrigatório)
DISCORD_TOKEN=seu_token_do_bot_aqui

# OpenAI API Key (obrigatório)
OPENAI_API_KEY=sua_chave_api_aqui

# Opcional: Modelo da IA (padrão: gpt-3.5-turbo)
AI_MODEL=gpt-3.5-turbo

# Opcional: Temperatura da IA (0.0 a 2.0, padrão: 0.7)
AI_TEMPERATURE=0.7

# Opcional: Máximo de tokens por resposta (padrão: 500)
AI_MAX_TOKENS=500

# Opcional: Tamanho máximo do histórico por canal (padrão: 10)
MAX_HISTORY_SIZE=10
```

### Como obter o Token do Discord Bot

1. Acesse [Discord Developer Portal](https://discord.com/developers/applications)
2. Crie uma nova aplicação ou selecione uma existente
3. Vá em "Bot" no menu lateral
4. Clique em "Add Bot"
5. Copie o token (revele-o se necessário)
6. Ative as seguintes opções:
   - **MESSAGE CONTENT INTENT** (obrigatório)
   - **SERVER MEMBERS INTENT** (recomendado)

### Como obter a API Key da OpenAI

1. Acesse [OpenAI Platform](https://platform.openai.com/)
2. Faça login ou crie uma conta
3. Vá em "API Keys"
4. Clique em "Create new secret key"
5. Copie a chave (ela só aparece uma vez!)

## 💡 Uso

### Primeiros Passos

1. **Adicione o bot ao seu servidor Discord:**
   - No Discord Developer Portal, vá em "OAuth2" > "URL Generator"
   - Selecione o escopo `bot` e as permissões necessárias
   - Use a URL gerada para adicionar o bot

2. **Ative a IA em um canal:**
   ```
   /chatia add canal:#geral
   ```

3. **Comece a conversar:**
   - Envie mensagens no canal ativado
   - O bot responderá automaticamente!

### Exemplos de Uso

**Criar diferentes personalidades por canal:**
```
/chatia set-prompt canal:#suporte texto:Você é um assistente de suporte técnico profissional.
/chatia set-prompt canal:#diversao texto:Você é um bot divertido e descontraído que faz piadas.
```

**Gerenciar múltiplos canais:**
```
/chatia add canal:#geral
/chatia add canal:#suporte
/chatia list
```

**Limpar histórico quando necessário:**
```
/chatia clear canal:#geral
```

## 📁 Estrutura do Projeto

```
ChatIABot/
├── src/
│   ├── bot/
│   │   ├── client.py              # Cliente principal do bot
│   │   ├── commands/
│   │   │   └── chatia.py          # Comandos slash
│   │   └── events/
│   │       └── on_message.py      # Evento de mensagem
│   ├── ai/
│   │   ├── provider.py            # Interface abstrata de IA
│   │   └── openai_provider.py     # Implementação OpenAI
│   ├── database/
│   │   ├── database.py            # Gerenciamento de DB
│   │   └── chat_repository.py     # Repositório de chats
│   ├── services/
│   │   └── ChatService.py         # Serviço principal
│   ├── models/
│   │   └── ChatContext.py         # Modelo de contexto
│   └── utils/
│       ├── logger.py               # Sistema de logs
│       └── config.py               # Configurações
├── data/                           # Banco de dados (gerado automaticamente)
├── main.py                         # Ponto de entrada
├── requirements.txt                # Dependências
├── .env.example                    # Exemplo de configuração
├── .gitignore
└── README.md
```

## 🏗️ Arquitetura

O projeto segue os princípios de **Arquitetura Limpa**:

### Camadas

1. **Bot Layer** (`src/bot/`)
   - Cliente Discord
   - Comandos e eventos

2. **Service Layer** (`src/services/`)
   - Lógica de negócio
   - Orquestração de operações

3. **AI Layer** (`src/ai/`)
   - Interface abstrata para provedores
   - Implementações concretas (OpenAI, etc.)

4. **Data Layer** (`src/database/`)
   - Persistência de dados
   - Repositórios

5. **Models** (`src/models/`)
   - Entidades de domínio
   - Estruturas de dados

6. **Utils** (`src/utils/`)
   - Configurações
   - Logging
   - Utilitários gerais

### Design Patterns

- **Repository Pattern**: Para acesso a dados
- **Strategy Pattern**: Para diferentes provedores de IA
- **Dependency Injection**: Para facilitar testes e manutenção

## 🗺️ Roadmap

### Funcionalidades Futuras

- [ ] Suporte a múltiplos provedores de IA (Anthropic, Google, etc.)
- [ ] IA por usuário (contexto individual)
- [ ] IA por thread (contextos em threads do Discord)
- [ ] Dashboard web para gerenciamento
- [ ] Sistema de rate limiting por usuário
- [ ] Comandos de administração avançados
- [ ] Suporte a imagens nas mensagens
- [ ] Integração com outros serviços (webhooks, APIs)
- [ ] Sistema de plugins/extensões
- [ ] Métricas e analytics

### Melhorias Técnicas

- [ ] Testes unitários e de integração
- [ ] CI/CD com GitHub Actions
- [ ] Dockerização
- [ ] Documentação de API
- [ ] Suporte a múltiplos idiomas

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer um fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abrir um Pull Request

### Padrões de Código

- Use type hints
- Siga PEP 8
- Documente funções e classes
- Mantenha testes atualizados

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👤 Autor

**theuswq**

- GitHub: [@theuswq](https://github.com/theuswq)
- Projeto: [ChatIABot](https://github.com/theuswq/chatiabot)

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!

