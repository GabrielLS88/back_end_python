from app.infrastructure.database.comanda.comanda_service import update_comanda

async def atualizar_comanda_use_case(dados):
    try:
        resultado = await update_comanda(dados)
        return resultado
    except Exception as e:
        print(f"Erro ao atualizar comanda no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
