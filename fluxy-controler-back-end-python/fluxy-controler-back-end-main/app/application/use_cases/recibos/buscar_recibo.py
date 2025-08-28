from app.infrastructure.database.recibos.recibos_service import get_recibos

async def listar_recibos_use_case():
    try:
        lista = await get_recibos()
        return lista
    except Exception as e:
        print(f"Erro ao listar recibos no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
