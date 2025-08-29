# 🔍 Validador de CPF com Interface Gráfica

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![API](https://img.shields.io/badge/API-CPFHub.io-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Uma aplicação desktop para validação de CPF em tempo real utilizando a API do CPF Hub.

</div>

## 📋 Sobre o Projeto

Este projeto é uma aplicação desktop desenvolvida em Python com interface gráfica Tkinter que permite validar CPFs em tempo real consultando diretamente a Receita Federal através da API do [CPF Hub](https://www.cpfhub.io).

### ✨ Funcionalidades

- 🔢 **Validação de CPF**: Verifica se o CPF é válido matematicamente
- 📅 **Validação de Data**: Confirma se a data de nascimento está no formato correto
- 🌐 **Consulta em Tempo Real**: Consulta oficial na Receita Federal via API
- 🖥️ **Interface Amigável**: Interface gráfica intuitiva e fácil de usar
- ⚡ **Resposta Rápida**: Processamento em ~1800ms
- 🔒 **Segurança**: Dados protegidos e conformidade com LGPD

## 🚀 Como Começar

### Pré-requisitos

- Python 3.x instalado
- pip (gerenciador de pacotes do Python)
- Conta no [CPF Hub](https://www.cpfhub.io) para obter token da API

### 📦 Instalação

1. **Clone o repositório**
   ```bash
   git clone https://github.com/BrunoPinheiofe/consulta-cpf.git
   cd consulta-cpf
   ```

2. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```
   
   Ou instale manualmente:
   ```bash
   pip install requests python-dotenv
   ```

3. **Configure o token da API**
   
   Copie o arquivo de exemplo:
   ```bash
   cp .env-example .env
   ```
   
   Edite o arquivo `.env` e adicione seu token:
   ```bash
   API_TOKEN='seu_token_aqui'
   ```

## 🔑 Como Obter o Token da API

### Passo 1: Criar Conta
1. Acesse [CPF Hub](https://www.cpfhub.io)
2. Clique em **"Criar Conta"**
3. Preencha seus dados e confirme o email

### Passo 2: Gerar Token
1. Faça login na sua conta
2. Acesse o painel de controle
3. Vá para a seção **"API Keys"**
4. Clique em **"Gerar Nova Chave"**
5. Copie o token gerado

### Passo 3: Configurar no Projeto
1. Abra o arquivo `.env`
2. Substitua `'your token api'` pelo seu token:
   ```bash
   API_TOKEN='chf_live_xxxxxxxxxxxxxxxxxxxxxxxx'
   ```

## 🎮 Como Usar

1. **Execute a aplicação**
   ```bash
   python main.py
   ```

2. **Interface da aplicação**
   - Digite o CPF no formato: `123.456.789-10`
   - Digite a data de nascimento no formato: `DD/MM/AAAA`
   - Clique em **"Validar"**

3. **Resultado**
   - ✅ Se válido: Exibe informações completas do CPF
   - ❌ Se inválido: Mostra mensagem de erro

## 📁 Estrutura do Projeto

```
📦 validador-cpf/
├── 📄 main.py           # Interface gráfica principal
├── 📄 api.py            # Integração com API do CPF Hub
├── 📄 validate.py       # Funções de validação local
├── 📄 requirements.txt  # Dependências do projeto
├── 📄 .env-example      # Exemplo de configuração
├── 📄 .env              # Configurações (criar após instalação)
├── 📄 LICENSE          # Licença do projeto
└── 📄 README.md         # Este arquivo
```

### 🔧 Descrição dos Arquivos

- **`main.py`**: Contém a interface gráfica Tkinter e lógica de interação
- **`api.py`**: Gerencia as requisições para a API do CPF Hub
- **`validate.py`**: Funções para validação local de CPF e data
- **`.env`**: Arquivo de configuração com o token da API

## 🌐 API do CPF Hub

### Características da API
- ⚡ **Performance**: ~1800ms de tempo de resposta
- 🔒 **Segurança**: Consulta oficial na Receita Federal
- 📊 **Uptime**: 99,9% de disponibilidade
- 📋 **Formato**: Retorno em JSON estruturado

### Exemplo de Resposta
```json
{
  "success": true,
  "data": {
    "name": "João da Silva",
    "status": "REGULAR",
    "situation": "ATIVO",
    "birthDate": "30/03/1985",
    "cpfNumber": "123.456.789-10",
    "registrationDate": "01/01/2000"
  }
}
```

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**: Linguagem principal
- **Tkinter**: Interface gráfica nativa do Python
- **Requests**: Para requisições HTTP
- **python-dotenv**: Gerenciamento de variáveis de ambiente
- **CPF Hub API**: Validação oficial de CPF

## 📋 Requisitos do Sistema

- **Sistema Operacional**: Windows, macOS, Linux
- **Python**: 3.6 ou superior
- **RAM**: Mínimo 256MB
- **Conexão**: Internet para consultas à API

## ⚠️ Tratamento de Erros

A aplicação trata os seguintes cenários:

- ❌ CPF com formato inválido
- ❌ Data de nascimento incorreta
- ❌ Falha na conexão com a API
- ❌ Token inválido ou expirado
- ❌ CPF não encontrado na Receita Federal

## 🔐 Segurança e Privacidade

- 🛡️ **LGPD Compliance**: Dados processados conforme LGPD
- 🔒 **Criptografia**: Comunicação segura via HTTPS
- 🚫 **Não Armazenamento**: Dados não são salvos localmente
- 🏛️ **Fonte Oficial**: Consulta direta na Receita Federal

## 💰 Planos da API

O CPF Hub oferece diferentes planos:

- 🆓 **Gratuito**: Teste limitado
- 💼 **Básico**: Para pequenas empresas
- 🏢 **Profissional**: Para médias empresas
- 🏭 **Enterprise**: Para grandes volumes

Consulte [preços atualizados](https://www.cpfhub.io) no site oficial.

## 🤝 Contribuindo

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📞 Suporte

- 📚 **Documentação**: [docs.cpfhub.io](https://www.cpfhub.io/docs)
- 🆘 **Suporte Técnico**: Disponível na plataforma CPF Hub
- 📊 **Status da API**: [status.cpfhub.io](https://www.cpfhub.io/status)
- ❓ **FAQ**: [cpfhub.io/faq](https://www.cpfhub.io/#faq)

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 🙏 Agradecimentos

- [CPF Hub](https://www.cpfhub.io) pela excelente API
- Comunidade Python pelo suporte
- Contribuidores do projeto

---

<div align="center">

**Desenvolvido com ❤️ em Python**

[![CPF Hub](https://img.shields.io/badge/Powered%20by-CPF%20Hub-orange)](https://www.cpfhub.io)

</div>
