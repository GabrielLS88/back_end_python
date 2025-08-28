from app.application.adapters.email.disparoEmail import disparoEmail
    
    
async def enviarDisparoDeEmail(body):
    try:
        lista = await disparoEmail(body)
        return lista
    except Exception as e:
        print(f"Erro ao disparar email: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
