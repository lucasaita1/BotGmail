import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def enviar_email(remetente, senha, destinatario, assunto, corpo):
    # Configurações do servidor SMTP (exemplo Gmail)
    smtp_host = 'smtp.gmail.com'
    smtp_port = 587

    # Criar mensagem
    msg = MIMEMultipart()
    msg['From'] = remetente
    msg['To'] = destinatario
    msg['Subject'] = assunto
    msg.attach(MIMEText(corpo, 'plain'))

    # Conectar no servidor SMTP e enviar email
    try:
        server = smtplib.SMTP(smtp_host, smtp_port)
        server.starttls()  # Segurança
        server.login(remetente, senha)
        server.send_message(msg)
        print('Email enviado com sucesso!')
    except Exception as e:
        print(f'Erro ao enviar email: {e}')
    finally:
        server.quit()

# Exemplo de uso
if __name__ == '__main__':
    remetente = 'seuemail@gmail.com'
    senha = 'sua_senha_app_ou_senha'
    destinatario = 'destinatario@exemplo.com'
    assunto = 'Teste automatizado'
    corpo = 'Olá! Esse é um email enviado automaticamente pelo Python.'

    enviar_email(remetente, senha, destinatario, assunto, corpo)