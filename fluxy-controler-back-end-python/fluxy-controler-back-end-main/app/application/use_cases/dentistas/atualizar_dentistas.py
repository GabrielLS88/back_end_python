from app.infrastructure.database.dentistas.dentistas_services import update_dentista

async def atualizar_dentista_use_case(dados):
    try:
        resultado = await update_dentista(dados)
        return resultado
    except Exception as e:
        print(f"Erro ao atualizar dentista no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
