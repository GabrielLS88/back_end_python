from app.infrastructure.database.servicos.servicos_service import get_servicos

async def listar_servicos_use_case(id_user):
    try:
        servicos_list = await get_servicos(id_user)
        return servicos_list

    except Exception as e:
        print(f"Erro ao listar serviços no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
