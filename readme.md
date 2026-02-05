# SendGrid com Python

Projeto simples para envio de emails usando a API do SendGrid.

## 📋 Pré-requisitos

- Python 3.7+
- Conta no SendGrid com API Key ativa
- pip (gerenciador de pacotes Python)

## 🚀 Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd sendgrid-with-python
```

2. Instale as dependências:
```bash
pip install sendgrid python-dotenv
```

3. Configure as variáveis de ambiente:
   - Copie o arquivo `env_example` para `.env`
   - Preencha as variáveis:
     - `SENDGRID_API_KEY`: sua chave da API do SendGrid
     - `SENDER_EMAIL`: email remetente verificado no SendGrid
     - `RECIPIENT_EMAIL`: email destinatário
     - `LINK_URL`: URL para incluir no corpo do email

## 📧 Como usar

Execute o arquivo principal:
```bash
python main.py
```

O script enviará um email de teste com um link personalizado para o destinatário configurado.

## 📁 Estrutura

- `main.py`: cliente SendGrid e envio do email
- `template_email.py`: configuração do template de email
- `env_example`: exemplo de variáveis de ambiente
- `.env`: suas configurações (não commitar)

## 🔒 Segurança

⚠️ **Importante**: Nunca commite o arquivo `.env` com suas credenciais. Ele já está no `.gitignore`.

