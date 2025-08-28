from app.infrastructure.database.servicos.servicos_service import delete_servico

async def deletar_servico_use_case(id_servico):
    try:
        resultado = await delete_servico(id_servico)
        return resultado
    except Exception as e:
        print(f"Erro ao deletar serviço no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
