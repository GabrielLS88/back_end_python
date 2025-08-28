import os
import sqlite3

# Caminho do banco
def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'fluxy.db')


# GET - Lista todos os dentistas
async def get_dentistas():
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM dentistas")
        resultados = cursor.fetchall()
        conn.close()

        dentistas = [
            {
                "idDentista": row[0],
                "idUserResponsavel": row[1],
                "nomeDentista": row[2],
                "emailDentista": row[3],
                "telefoneDentista": row[4],
                "cpfDentista": row[5],
                "cnpjDentista": row[6],
                "nomeClinicaDentista": row[7],
                "enderecoDentista": row[8],
                "statusDentista": row[9]
            }
            for row in resultados
        ]
        return dentistas
    except Exception as e:
        return {"status": False, "mensagem": f"Erro ao buscar dentistas: {str(e)}"}


# CREATE - Cria um novo dentista
async def create_dentista(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        insert = """
            INSERT INTO dentistas (
                idUserResponsavel, nomeDentista, emailDentista, telefoneDentista,
                cpfDentista, cnpjDentista, nomeClinicaDentista, enderecoDentista, statusDentista
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        cursor.execute(insert, (
            dados["idUserResponsavel"],
            dados["nomeDentista"],
            dados["emailDentista"],
            dados["telefoneDentista"],
            dados["cpfDentista"],
            dados["cnpjDentista"],
            dados["nomeClinicaDentista"],
            dados["enderecoDentista"],
            "ativo"
        ))

        conn.commit()
        novo_id = cursor.lastrowid
        conn.close()

        return {
            "status": True,
            "mensagem": "Dentista cadastrado com sucesso.",
            "id_dentista": novo_id
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao cadastrar dentista: {str(e)}"
        }


# UPDATE - Atualiza dados de um dentista
async def update_dentista(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        update = """
            UPDATE dentistas SET
                nomeDentista = ?, emailDentista = ?, telefoneDentista = ?,
                cpfDentista = ?, cnpjDentista = ?, nomeClinicaDentista = ?, enderecoDentista = ?, statusDentista = ?
            WHERE idDentista = ?
        """
        cursor.execute(update, (
            dados["nomeDentista"],
            dados["emailDentista"],
            dados["telefoneDentista"],
            dados["cpfDentista"],
            dados["cnpjDentista"],
            dados["nomeClinicaDentista"],
            dados["enderecoDentista"],
            dados["idDentista"],
            dados["statusDentista"]
        ))

        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Dentista atualizado com sucesso."
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao atualizar dentista: {str(e)}"
        }


# DELETE - Remove um dentista pelo ID
async def delete_dentista(id_dentista):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM dentistas WHERE idDentista = ?", (id_dentista,))
        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Dentista removido com sucesso."
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao remover dentista: {str(e)}"
        }


# EXTRA - Valida se dentista já existe por email
async def validar_dentista_por_email(email):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM dentistas WHERE emailDentista = ?", (email,))
        resultado = cursor.fetchone()
        conn.close()

        if resultado:
            return {
                "status": True,
                "mensagem": "Dentista já cadastrado.",
                "idDentista": resultado[0]
            }
        else:
            return {
                "status": False,
                "mensagem": "Dentista não encontrado."
            }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro na validação do dentista: {str(e)}"
        }
