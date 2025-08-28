from app.infrastructure.database.comanda.comanda_service import delete_comanda

async def deletar_comanda_use_case(id_comanda):
    try:
        resultado = await delete_comanda(id_comanda)
        return resultado
    except Exception as e:
        print(f"Erro ao deletar comanda no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
