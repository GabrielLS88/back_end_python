from app.infrastructure.database.dentistas.dentistas_services import delete_dentista

async def deletar_dentista_use_case(id_dentista):
    try:
        resultado = await delete_dentista(id_dentista)
        return resultado
    except Exception as e:
        print(f"Erro ao deletar dentista no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
