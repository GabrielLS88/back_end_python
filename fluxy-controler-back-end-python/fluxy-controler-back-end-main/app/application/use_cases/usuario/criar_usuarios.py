
from app.infrastructure.database.usuario.usario_service import create_user

async def receber_dados_para_criacao(body):
    print(body)
    if not body.get("nomeUser") or not body.get("emailUser") or not body.get("senhaUser") or not body.get("telefoneUser"):
        return {
            "status": False,
            "mensagem": "Alguns dados não foram passados de acordo com o esperado."
        }
   
    response_criacao = await create_user(body)
    return response_criacao