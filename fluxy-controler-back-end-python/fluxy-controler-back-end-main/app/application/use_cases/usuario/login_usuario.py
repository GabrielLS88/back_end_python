#buscar_usuarios
from app.infrastructure.database.usuario.usario_service import validar_login

async def validar_acesso_usuario_use_case(body):
    validar_acesso_usuario = await validar_login(body)
    return validar_acesso_usuario