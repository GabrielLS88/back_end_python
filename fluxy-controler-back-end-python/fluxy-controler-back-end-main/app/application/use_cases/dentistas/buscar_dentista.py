from app.infrastructure.database.dentistas.dentistas_services import get_dentistas

async def listar_dentistas_use_case():
    try:
        dentistas_list = await get_dentistas()
        return dentistas_list
    except Exception as e:
        print(f"Erro ao listar dentistas no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
