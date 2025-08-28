#buscar_usuarios
from app.infrastructure.database.usuario.usario_service import get_user

async def buscar_usuarios():
    consulta_usuarios = await get_user()
    return consulta_usuarios