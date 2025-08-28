from app.infrastructure.database.servicos.servicos_service import create_servico

async def criar_servico_use_case(dados):
    try:
        servico_criado = await create_servico(dados)
        return servico_criado
    except Exception as e:
        print(f"Erro ao criar serviço no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
