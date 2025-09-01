# 🚀 Guia Completo de Deploy - R2R Landing Page

## 📋 Pré-requisitos
- Conta no GitHub
- Código do projeto no GitHub
- Senha de app do Gmail configurada

---

## 🌟 **OPÇÃO 1: Render (Recomendado - Gratuito)**

### **Passo a Passo:**

#### 1. Preparar o Repositório
```bash
# Certifique-se de que todos os arquivos estão no GitHub
git add .
git commit -m "Preparando para deploy"
git push origin main
```

#### 2. Configurar Render
1. Acesse [render.com](https://render.com)
2. Faça login com GitHub
3. Clique em "New +" → "Blueprint"
4. Conecte seu repositório
5. Render detectará automaticamente o `render.yaml`

#### 3. Configurar Variáveis de Ambiente
1. No dashboard do Render, vá em "Environment"
2. Adicione:
   - `EMAIL_PASSWORD`: sua senha de app do Gmail

#### 4. URLs Geradas
- **Frontend**: `https://r2r-frontend.onrender.com`
- **Backend**: `https://r2r-backend.onrender.com`

#### 5. Atualizar Frontend
Edite o `script.js` e troque:
```javascript
// De:
const response = await fetch('http://localhost:5000/send-email', {

// Para:
const response = await fetch('https://r2r-backend.onrender.com/send-email', {
```

---

## ⚡ **OPÇÃO 2: Vercel + Railway (Profissional)**

### **Frontend no Vercel:**
```bash
# Instalar Vercel CLI
npm i -g vercel

# Deploy
vercel

# Configurar domínio personalizado
vercel domains add seu-dominio.com
```

### **Backend no Railway:**
1. Acesse [railway.app](https://railway.app)
2. Conecte GitHub
3. Selecione o repositório
4. Configure variáveis de ambiente
5. Deploy automático

---

## 🎯 **OPÇÃO 3: Netlify + Heroku (Clássico)**

### **Frontend no Netlify:**
1. Acesse [netlify.com](https://netlify.com)
2. Arraste a pasta do projeto
3. Configure domínio personalizado

### **Backend no Heroku:**
```bash
# Instalar Heroku CLI
# Criar app
heroku create r2r-backend

# Configurar variáveis
heroku config:set EMAIL_PASSWORD=sua_senha

# Deploy
git push heroku main
```

---

## 🔧 **Configurações Específicas**

### **Para Render:**
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:app`
- **Port**: 10000 (configurado no gunicorn.conf.py)

### **Para Vercel:**
- Crie arquivo `vercel.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "*.html",
      "use": "@vercel/static"
    }
  ]
}
```

### **Para Netlify:**
- Crie arquivo `netlify.toml`:
```toml
[build]
  publish = "."
  command = "echo 'Site estático'"

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200
```

---

## 🌐 **Domínio Personalizado**

### **Comprar Domínio:**
- **Namecheap**: $10/ano
- **GoDaddy**: $12/ano
- **Google Domains**: $12/ano

### **Configurar DNS:**
1. Aponte para os servidores do seu provedor
2. Configure CNAME para o subdomínio
3. Aguarde propagação (24-48h)

---

## 📊 **Monitoramento**

### **Render Dashboard:**
- Logs em tempo real
- Métricas de performance
- Status de saúde

### **Google Analytics:**
```html
<!-- Adicione no <head> do index.html -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

---

## 🚨 **Troubleshooting**

### **Erro 500 no Backend:**
- Verifique logs no dashboard
- Confirme variáveis de ambiente
- Teste localmente primeiro

### **CORS Error:**
- Verifique se o frontend está apontando para a URL correta
- Confirme se o backend está rodando

### **Email não envia:**
- Verifique senha de app do Gmail
- Confirme se a verificação em duas etapas está ativa

---

## 💰 **Custos Estimados**

### **Gratuito:**
- **Render**: $0/mês (com limitações)
- **Vercel**: $0/mês (100GB bandwidth)
- **Netlify**: $0/mês (100GB bandwidth)

### **Pago (quando crescer):**
- **Render**: $7/mês por serviço
- **Vercel Pro**: $20/mês
- **Netlify Pro**: $19/mês

---

## 🎯 **Recomendação Final**

**Para começar**: Use **Render** (gratuito e fácil)
**Para produção**: Use **Vercel + Railway** (mais profissional)

**Próximos passos:**
1. Escolha uma opção
2. Siga o passo a passo
3. Configure domínio personalizado
4. Adicione Google Analytics
5. Teste tudo funcionando

---

**Precisa de ajuda?** Me avise qual opção escolheu que te ajudo com os detalhes específicos! 🚀 