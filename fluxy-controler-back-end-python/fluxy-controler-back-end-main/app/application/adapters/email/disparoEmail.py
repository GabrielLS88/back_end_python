import smtplib
from email.message import EmailMessage

# Informações da conta
EMAIL = 'contatofluxybyte@gmail.com'
SENHA = 'yuoo qrxb aiyk ehxy'


# Criar a mensagem


# Enviar o e-mail
async def disparoEmail(body):
    try:
        titulo = body.get("titulo")
        emailReceptor = body.get("email")
        mensagemEmail = body.get("corpoDoEmail")
        msg = EmailMessage()
        msg['Subject'] = titulo
        msg['From'] = EMAIL
        msg['To'] = emailReceptor
        msg.set_content(mensagemEmail)
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL, SENHA)
            smtp.send_message(msg)
        return {
            "status": "true",
            "mensagem": "Solicitação enviada com sucesso. Fique atento ao seu e-mail, entraremos em contato em breve!"
        }
    except Exception as e:
        return {
            "status": "false",
            "mensagem": f'Erro ao enviar o e-mail: {e}'
        }
