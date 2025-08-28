from app.infrastructure.database.dentistas.dentistas_services import create_dentista

async def criar_dentista_use_case(dados):
    try:
        dentista_criado = await create_dentista(dados)
        return dentista_criado
    except Exception as e:
        print(f"Erro ao criar dentista no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
