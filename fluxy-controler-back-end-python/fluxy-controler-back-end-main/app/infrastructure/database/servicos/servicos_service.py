

import os
import sqlite3

# Caminho do banco
def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'fluxy.db')


# GET - Lista todos os serviços
async def get_servicos(id_user):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM servicos WHERE idUserResponsavel = ? AND statusServico = 'ativo'", (id_user,))
        resultados = cursor.fetchall()
        conn.close()

        servicos = [
            {
                "idServico": row[0],
                "idUserResponsavel": row[1],
                "nomeServico": row[2],
                "valorServico": row[3],
                "statusServico": row[4]
            }
            for row in resultados
        ]
        return servicos
    except Exception as e:
        return {"status": False, "mensagem": f"Erro ao buscar serviços: {str(e)}"}


# CREATE - Cria um novo serviço
async def create_servico(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        insert = """
            INSERT INTO servicos (idUserResponsavel, nomeServico, valorServico, statusServico)
            VALUES (?, ?, ?, ?)
        """
        cursor.execute(insert, (
            dados["idUserResponsavel"],
            dados["nomeServico"],
            dados["valorServico"],
            "ativo"
        ))

        conn.commit()
        novo_id = cursor.lastrowid
        conn.close()

        return {
            "status": True,
            "mensagem": "Serviço criado com sucesso.",
            "id_servico": novo_id
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao criar serviço: {str(e)}"
        }


# UPDATE - Atualiza um serviço
async def update_servico(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        update = """
            UPDATE servicos SET 
                nomeServico = ?, valorServico = ?, statusServico = ?
            WHERE idServico = ?
        """
        cursor.execute(update, (
            dados["nomeServico"],
            dados["valorServico"],
            dados["idServico"],
            dados["statusServico"]
        ))

        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Serviço atualizado com sucesso."
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao atualizar serviço: {str(e)}"
        }


# DELETE - Exclui um serviço
async def delete_servico(id_servico):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM servicos WHERE idServico = ?", (id_servico,))
        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Serviço apagado com sucesso."
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao apagar serviço: {str(e)}"
        }


# EXTRA - Valida se serviço já existe (exemplo por nome e responsável)
async def validar_servico_existente(nomeServico, idUserResponsavel):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM servicos WHERE nomeServico = ? AND idUserResponsavel = ?
        """, (nomeServico, idUserResponsavel))

        resultado = cursor.fetchone()
        conn.close()

        if resultado:
            return {
                "status": True,
                "mensagem": "Serviço já cadastrado.",
                "idServico": resultado[0]
            }
        else:
            return {
                "status": False,
                "mensagem": "Serviço não encontrado."
            }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro na validação do serviço: {str(e)}"
        }
