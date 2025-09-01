# R2R - Landing Page

Landing page moderna e responsiva para a empresa júnior R2R (Rail to Rail), especializada em soluções eletrônicas.

## 🚀 Características

- **Design Moderno**: Interface limpa e profissional
- **Totalmente Responsiva**: Funciona perfeitamente em desktop, tablet e mobile
- **Animações Suaves**: Efeitos visuais elegantes
- **Formulário de Contato**: Com validação e notificações
- **Navegação Suave**: Scroll automático para seções
- **Cores da Marca**: Usando as cores oficiais da R2R (#1e3254 e #00bf63)

## 📁 Estrutura do Projeto

```
Landing page R2R/
├── index.html          # Página principal
├── styles.css          # Estilos CSS
├── script.js           # JavaScript para interatividade
└── README.md           # Este arquivo
```

## 🛠️ Como Usar

### 1. Visualizar a Página

**Opção 1 - Live Server (Recomendado):**
1. Instale a extensão "Live Server" no VS Code
2. Clique com o botão direito no arquivo `index.html`
3. Selecione "Open with Live Server"

**Opção 2 - Abrir Diretamente:**
1. Dê duplo clique no arquivo `index.html`
2. A página abrirá no seu navegador padrão

### 2. Configurar Sistema de Emails (Opcional)

Para receber emails do formulário de contato:

1. **Siga as instruções em `SETUP_BACKEND.md`**

### 3. Personalizar Conteúdo

#### Informações de Contato
Edite o arquivo `index.html` e altere:
- Email: `contato.ej.r2r@gmail.com`
- Localização: `Florianópolis, IFSC`

#### Logo da Empresa
1. Substitua o SVG atual pela sua logo real
2. Ou adicione uma imagem:
```html
<img src="caminho/para/sua/logo.png" alt="R2R Logo" class="logo-img">
```

#### Redes Sociais
Edite os links no footer:
```html
<a href="https://linkedin.com/company/r2r"><i class="fab fa-linkedin"></i></a>
<a href="https://instagram.com/r2r"><i class="fab fa-instagram"></i></a>
<a href="https://github.com/r2r"><i class="fab fa-github"></i></a>
```

## 🎨 Personalização

### Cores
As cores estão definidas no arquivo `styles.css`:
```css
:root {
    --primary-color: #1e3254;    /* Azul escuro */
    --accent-color: #00bf63;     /* Verde */
}
```

### Fontes
A página usa a fonte Inter do Google Fonts. Para alterar:
1. Mude o link no `<head>` do HTML
2. Atualize `font-family` no CSS

### Conteúdo
- **Seção Hero**: Título principal e subtítulo
- **Sobre**: Descrição da empresa e diferenciais
- **Serviços**: Lista de serviços oferecidos
- **Contato**: Informações e formulário

## 📱 Responsividade

A página é totalmente responsiva e se adapta a:
- **Desktop**: Layout completo com 2 colunas
- **Tablet**: Layout adaptado para telas médias
- **Mobile**: Layout em coluna única com menu hambúrguer

## 🔧 Funcionalidades JavaScript

- **Navegação Móvel**: Menu hambúrguer para dispositivos móveis
- **Scroll Suave**: Navegação automática entre seções
- **Animações**: Elementos aparecem conforme o scroll
- **Validação de Formulário**: Verifica campos obrigatórios
- **Notificações**: Feedback visual para ações do usuário
- **Contadores Animados**: Estatísticas com animação

## 📧 Formulário de Contato

O formulário inclui:
- Validação de campos obrigatórios
- Verificação de email válido
- Notificações de sucesso/erro
- Reset automático após envio

**Para conectar com backend real:**
1. Substitua a simulação no `script.js`
2. Adicione integração com API de email (ex: EmailJS, Formspree)
3. Configure CORS se necessário

## 🌐 Hospedagem

### Opções Gratuitas:
- **GitHub Pages**: Conecte seu repositório
- **Netlify**: Arraste a pasta do projeto
- **Vercel**: Deploy automático do GitHub

### Opções Pagas:
- **Hostinger**: Hospedagem compartilhada
- **DigitalOcean**: VPS para mais controle
- **AWS S3**: Para sites estáticos

## 🔍 SEO

A página inclui:
- Meta tags para SEO
- Títulos e descrições otimizados
- Estrutura HTML semântica
- Imagens com alt text

## 📊 Analytics

Para adicionar Google Analytics:
1. Crie uma conta no Google Analytics
2. Adicione o código de rastreamento no `<head>` do HTML

## 🐛 Solução de Problemas

### Página não carrega:
- Verifique se todos os arquivos estão na mesma pasta
- Confirme se o Live Server está rodando

### Estilos não aplicam:
- Verifique se o arquivo `styles.css` está no local correto
- Limpe o cache do navegador (Ctrl+F5)

### JavaScript não funciona:
- Abra o Console do navegador (F12) para ver erros
- Verifique se o arquivo `script.js` está carregado

## 📞 Suporte

Para dúvidas ou problemas:
- Verifique se todas as extensões recomendadas estão instaladas
- Teste em diferentes navegadores
- Confirme se os arquivos não foram corrompidos

## 🎯 Próximos Passos

1. **Adicionar Logo Real**: Substitua o SVG pela logo oficial
2. **Configurar Contatos**: Atualize emails e telefones reais
3. **Integrar Backend**: Conecte o formulário com sistema real
4. **Adicionar Analytics**: Configure Google Analytics
5. **Otimizar SEO**: Adicione mais meta tags e conteúdo
6. **Testar Performance**: Use Google PageSpeed Insights

---

**Desenvolvido para R2R - Rail to Rail** 🚀
*Soluções eletrônicas de alta performance* 