from app.infrastructure.database.recibos.recibos_service import delete_recibo

async def deletar_recibo_use_case(id_recibo):
    try:
        resultado = await delete_recibo(id_recibo)
        return resultado
    except Exception as e:
        print(f"Erro ao deletar recibo no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
