# R2R - Landing Page

Landing page profissional para a empresa júnior R2R (Rail to Rail), especializada em soluções eletrônicas.

## 🚀 **Deploy Automático**

- **Frontend:** GitHub Pages (gratuito)
- **Backend:** Render (gratuito)
- **URL:** `https://[seu-usuario].github.io/[nome-do-repo]`

## 📁 **Estrutura do Projeto**

```
r2r-landing-page/
├── .github/
│   └── workflows/
│       └── deploy-backend.yml    # Deploy automático do backend
├── docs/                         # GitHub Pages (frontend)
│   ├── index.html
│   ├── styles.css
│   ├── script.js
│   └── assets/
│       └── logo/
├── backend/                      # API Python
│   ├── app.py
│   ├── requirements.txt
│   └── .env
├── README.md
└── .gitignore
```

## 🛠️ **Tecnologias**

- **Frontend:** HTML5, CSS3, JavaScript
- **Backend:** Python, Flask, Gunicorn
- **Email:** SMTP (Gmail)
- **Deploy:** GitHub Pages + Render

## 🚀 **Como Usar**

### **1. Configurar GitHub Pages**

1. Vá em **Settings** > **Pages**
2. **Source:** Deploy from a branch
3. **Branch:** main
4. **Folder:** /docs
5. **Save**

### **2. Configurar Backend no Render**

1. Crie conta no [Render.com](https://render.com)
2. **New Web Service**
3. Conecte com GitHub
4. Selecione o repositório
5. Configure:
   - **Name:** r2r-backend
   - **Environment:** Python 3
   - **Build Command:** `pip install -r backend/requirements.txt`
   - **Start Command:** `cd backend && gunicorn app:app`
   - **Plan:** Free

### **3. Configurar Variáveis de Ambiente**

No Render, adicione:
- `EMAIL_PASSWORD`: Sua senha de app do Gmail

### **4. Configurar GitHub Actions (Opcional)**

Para deploy automático, adicione secrets no GitHub:
- `RENDER_TOKEN`: Token do Render
- `RENDER_SERVICE_ID`: ID do serviço no Render

## 📧 **Configuração de Email**

1. Ative 2FA no Gmail
2. Gere senha de app
3. Adicione no Render como `EMAIL_PASSWORD`

## 🔧 **Desenvolvimento Local**

```bash
# Frontend
cd docs
python -m http.server 8000

# Backend
cd backend
pip install -r requirements.txt
python app.py
```

## 📱 **Responsivo**

- Mobile-first design
- Breakpoints: 768px, 1024px, 1200px
- Navegação mobile otimizada

## 🎨 **Design**

- Cores da marca: `#1e3254` e `#00bf63`
- Fonte: Inter (Google Fonts)
- Animações suaves
- Gradientes modernos

## 📞 **Contato**

- **Email:** contato.ej.r2r@gmail.com
- **Localização:** Florianópolis, IFSC

---

**R2R - Rail to Rail** | Empresa Júnior de Eletrônica 