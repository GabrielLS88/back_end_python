import os
import sqlite3
import bcrypt

# Função para obter o caminho do banco
def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'fluxy.db')


# GET - Lista todos os usuários
async def get_user():
    db_path = get_db_path()
    conn = sqlite3.connect(db_path, timeout=10)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    resultados = cursor.fetchall()
    conn.close()

    usuarios = [
        {
            "id": row[0],
            "nomeUser": row[1],
            "emailUser": row[2],
            "senhaUser": row[3].decode("utf-8") if isinstance(row[3], bytes) else row[3],
            "telefoneUser": row[4],
            "cpfUser": row[5],
            "cnpjUser": row[6],
            "nomeEmpresaUser": row[7],
            "status": row[8] if len(row) > 8 else None
        }
        for row in resultados
    ]
    return usuarios


# CREATE - Cria um novo usuário com senha criptografada
async def create_user(dados):
    try:
        db_path = get_db_path()
        nomeUser = dados["nomeUser"]
        emailUser = dados["emailUser"]
        senhaUser = dados["senhaUser"].encode('utf-8')
        telefoneUser = dados["telefoneUser"]
        cpfUser = dados["cpfUser"]
        cnpjUser = dados["cnpjUser"]
        nomeEmpresaUser = dados["nomeEmpresaUser"]
        status = dados["status"]
        

        # Criptografar senha
        senha_criptografada = bcrypt.hashpw(senhaUser, bcrypt.gensalt())

        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        insert = "INSERT INTO usuarios (nomeUser, emailUser, senhaUser, telefoneUser, cpfUser, cnpjUser, nomeEmpresaUser, status) VALUES (?, ?, ?, ?, ? ,?, ?, ?)"
        cursor.execute(insert, (nomeUser, emailUser, senha_criptografada, telefoneUser, cpfUser, cnpjUser, nomeEmpresaUser, status))

        conn.commit()
        novo_id = cursor.lastrowid
        conn.close()

        return {
            "status": True,
            "mensagem": "Usuário criado com sucesso.",
            "id_usuario": novo_id
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao criar usuário: {str(e)}"
        }
    finally:
        conn.close()


# UPDATE - Atualiza um usuário (inclui recriptografia de senha)
async def update_user(dados):
    try:
        db_path = get_db_path()
        nomeUser = dados.get("nomeUser")
        emailUser = dados.get("emailUser")
        senhaUser = dados.get("senhaUser")
        telefoneUser = dados.get("telefoneUser")
        cpfUser = dados.get("cpfUser")
        cnpjUser = dados.get("cnpjUser")
        nomeEmpresaUser = dados.get("nomeEmpresaUser")
        status = dados.get("status")
        
        # Se senha for informada, recriptografa
        if senhaUser:
            senha_bytes = senhaUser.encode('utf-8')
            senha_criptografada = bcrypt.hashpw(senha_bytes, bcrypt.gensalt())
        else:
            senha_criptografada = None

        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        # Verifica usuário pelo email
        cursor.execute("SELECT * FROM usuarios WHERE emailUser = ?", (emailUser,))
        consultaCliente = cursor.fetchone()

        if not consultaCliente:
            return {
                "status": False,
                "mensagem": "Usuário não encontrado."
            }

        # Montar query e parâmetros de update dinâmicos, para só atualizar campos que foram passados
        campos = []
        valores = []

        if nomeUser:
            campos.append("nomeUser = ?")
            valores.append(nomeUser)
        if senha_criptografada:
            campos.append("senhaUser = ?")
            valores.append(senha_criptografada)
        if telefoneUser:
            campos.append("telefoneUser = ?")
            valores.append(telefoneUser)
        if cpfUser:
            campos.append("cpfUser = ?")
            valores.append(cpfUser)
        if cnpjUser:
            campos.append("cnpjUser = ?")
            valores.append(cnpjUser)
        if nomeEmpresaUser:
            campos.append("nomeEmpresaUser = ?")
            valores.append(nomeEmpresaUser)
        if status:
            campos.append("status = ?")
            valores.append(status)

        if not campos:
            return {
                "status": False,
                "mensagem": "Nenhum dado para atualizar."
            }

        valores.append(emailUser)  # Para WHERE

        query = f"UPDATE usuarios SET {', '.join(campos)} WHERE emailUser = ?"
        cursor.execute(query, valores)

        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Usuário atualizado com sucesso."
        }
    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao atualizar usuário: {str(e)}"
        }
    finally:
        conn.close()



# DELETE - Exclui um usuário
async def delet_user(id_usuario):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM usuarios WHERE idUser = ?", (id_usuario,))

        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Usuário apagado com sucesso."
        }
    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao apagar usuário: {str(e)}"
        }
    finally:
        conn.close()



# LOGIN - Validação segura com comparação de hash
async def validar_login(dados):
    db_path = get_db_path()
    conn = sqlite3.connect(db_path, timeout=10)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE emailUser = ?", (dados["email"],))
    resultado = cursor.fetchone()
    conn.close()
    print(f"Resultado da consulta: {resultado}")
    if not resultado:
        return {
            "status": False,
            "mensagem": "Usuário ou senha inválidos."
        }

    senha_bd = resultado[3]  # senhaUser
    senha_informada = dados["password"].encode('utf-8')

    # Se senha_bd for string, converter para bytes:
    if isinstance(senha_bd, str):
        senha_bd = senha_bd.encode('utf-8')

    senha_valida = bcrypt.checkpw(senha_informada, senha_bd)

    if not senha_valida:
        return {
            "status": False,
            "mensagem": "Usuário ou senha inválidos."
        }

    usuario = {
        "id": resultado[0],
        "nomeUser": resultado[1],
        "emailUser": resultado[2],
        "telefoneUser": resultado[4],
        "cpfUser": resultado[5],
        "cnpjUser": resultado[6],
        "nomeEmpresaUser": resultado[7],
        "status": resultado[8] if len(resultado) > 8 else "false"
    }

    return {
        "status": True,
        "mensagem": "Usuário autenticado com sucesso.",
        "usuario": usuario
    }


