from app.infrastructure.database.comanda.comanda_service import get_comanda

async def listar_comanda_use_case(id_user):
    try:
        comanda_list = await get_comanda(id_user)
        return comanda_list
    except Exception as e:
        print(f"Erro ao listar comanda no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
