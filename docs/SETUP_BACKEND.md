# Configuração do Backend para Envio de Emails

## 🚀 Como configurar o sistema de envio de emails independente

### 1. Instalar dependências Python
```bash
pip install -r requirements.txt
```

### 2. Configurar senha de app do Gmail

**IMPORTANTE**: Por segurança, o Gmail não permite usar a senha normal da conta. Você precisa criar uma "senha de app":

1. Acesse sua conta Google: https://myaccount.google.com/
2. Vá em "Segurança" → "Verificação em duas etapas" (ative se não estiver)
3. Vá em "Senhas de app"
4. Selecione "Email" e gere uma senha de 16 caracteres
5. Copie essa senha

### 3. Criar arquivo .env
Crie um arquivo chamado `.env` na raiz do projeto com:
```
EMAIL_PASSWORD=sua_senha_de_app_aqui
```

### 4. Rodar o servidor
```bash
python app.py
```

O servidor ficará rodando em `http://localhost:5000`

### 5. Testar o formulário
Agora o formulário de contato enviará emails diretamente para `contato.ej.r2r@gmail.com` sem depender do Formspree!

## 🔧 Como funciona

- O frontend (HTML/JS) envia os dados do formulário para o backend Python
- O backend usa SMTP do Gmail para enviar o email
- Você recebe todas as mensagens no email configurado
- Sem limite de envios (diferente do Formspree)

## 🚨 Segurança

- Nunca compartilhe o arquivo `.env`
- Use sempre senhas de app (não a senha normal do Gmail)
- O arquivo `.env` já está no `.gitignore` para não ser commitado

## 📝 Personalização

Para personalizar o email recebido, edite o arquivo `app.py` na seção "Corpo do email". 