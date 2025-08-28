from app.infrastructure.database.recibos.recibos_service import create_recibo

async def criar_recibo_use_case(dados):
    try:
        recibo_criado = await create_recibo(dados)
        return recibo_criado
    except Exception as e:
        print(f"Erro ao criar recibo no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
