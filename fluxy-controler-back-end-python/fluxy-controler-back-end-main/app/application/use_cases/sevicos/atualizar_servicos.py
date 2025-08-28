from app.infrastructure.database.servicos.servicos_service import update_servico

async def atualizar_servico_use_case(dados):
    try:
        resultado = await update_servico(dados)
        return resultado
    except Exception as e:
        print(f"Erro ao atualizar serviço no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
