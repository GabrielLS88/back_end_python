from app.infrastructure.database.comanda.comanda_service import create_comanda

async def criar_comanda_use_case(dados):
    try:
        comanda_criado = await create_comanda(dados)
        return comanda_criado
    except Exception as e:
        print(f"Erro ao criar comanda no use case: {e}")
        return {
            "status": "false",
            "mensagem": str(e)
        }
