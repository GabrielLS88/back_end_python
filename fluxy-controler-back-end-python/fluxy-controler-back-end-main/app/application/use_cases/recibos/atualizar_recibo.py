from app.infrastructure.database.recibos.recibos_service import update_recibo

async def atualizar_recibo_use_case(dados):
    try:
        resultado = await update_recibo(dados)
        return resultado
    except Exception as e:
        print(f"Erro ao atualizar recibo no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
