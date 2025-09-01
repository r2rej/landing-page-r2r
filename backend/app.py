from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"})

@app.route('/send-email', methods=['POST'])
def send_email():
    try:
        data = request.json
        name = data.get('name')
        email = data.get('email')
        message = data.get('message')
        
        # Configurações do email
        sender_email = "contato.ej.r2r@gmail.com"  # Email que vai enviar
        receiver_email = "contato.ej.r2r@gmail.com"  # Email que vai receber
        password = os.getenv('EMAIL_PASSWORD')  # Senha do app do Gmail
        
        # Criar mensagem
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg['Subject'] = f"Nova mensagem do site R2R - {name}"
        
        # Corpo do email
        body = f"""
        Nova mensagem recebida através do site da R2R:
        
        Nome: {name}
        Email: {email}
        Mensagem:
        {message}
        
        ---
        Enviado automaticamente pelo sistema de contato da R2R
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Enviar email
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        text = msg.as_string()
        server.sendmail(sender_email, receiver_email, text)
        server.quit()
        
        return jsonify({"success": True, "message": "Email enviado com sucesso!"})
        
    except Exception as e:
        return jsonify({"success": False, "message": f"Erro ao enviar email: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 