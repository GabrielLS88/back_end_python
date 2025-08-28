import os
import sqlite3

# Função para obter o caminho do banco
def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'fluxy.db')


# GET - Lista todos os recibos
async def get_recibos():
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM recibos")
        resultados = cursor.fetchall()
        conn.close()
        recibos = [
            {
                "id": row[0],
                "idUserResponsavel": row[1],
                "dataRecibo": row[2],
                "valorRecibo": row[3],
                "descricaoRecibo": row[4],
                "nomePagadorRecibo": row[5],
                "cpfPagador": row[6],
                "cnpjPagador": row[7],
                "nomeEmissorRecibo": row[8],
                "cpfEmissorRecibo": row[9],
                "cnpjEmissorRecibo": row[10],
                "statusRecibo": row[11]
            }
            for row in resultados
        ]
        return recibos
    except Exception as e:
        return {"status": False, "mensagem": f"Erro ao buscar recibos: {str(e)}"}


# CREATE - Cria um novo recibo
async def create_recibo(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        insert = """
            INSERT INTO recibos (
                idUserResponsavel, dataRecibo, valorRecibo, descricaoRecibo,
                nomePagadorRecibo, cpfPagador, cnpjPagador,
                nomeEmissorRecibo, cpfEmissorRecibo, cnpjEmissorRecibo, statusRecibo
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?)
        """
        cursor.execute(insert, (
            dados["idUserResponsavel"],
            dados["dataRecibo"],
            dados["valorRecibo"],
            dados["descricaoRecibo"],
            dados["nomePagadorRecibo"],
            dados["cpfPagador"],
            dados["cnpjPagador"],
            dados["nomeEmissorRecibo"],
            dados["cpfEmissorRecibo"],
            dados["cnpjEmissorRecibo"],
            "ativo"
        ))

        conn.commit()
        novo_id = cursor.lastrowid
        conn.close()

        return {
            "status": True,
            "mensagem": "Recibo criado com sucesso.",
            "id_recibo": novo_id
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao criar recibo: {str(e)}"
        }


# UPDATE - Atualiza um recibo existente
async def update_recibo(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        update = """
            UPDATE recibos SET 
                dataRecibo = ?, valorRecibo = ?, descricaoRecibo = ?,
                nomePagadorRecibo = ?, cpfPagador = ?, cnpjPagador = ?,
                nomeEmissorRecibo = ?, cpfEmissorRecibo = ?, cnpjEmissorRecibo = ?, statusRecibo = ?
            WHERE idRecibo = ?
        """
        cursor.execute(update, (
            dados["dataRecibo"],
            dados["valorRecibo"],
            dados["descricaoRecibo"],
            dados["nomePagadorRecibo"],
            dados["cpfPagador"],
            dados["cnpjPagador"],
            dados["nomeEmissorRecibo"],
            dados["cpfEmissorRecibo"],
            dados["cnpjEmissorRecibo"],
            dados["idRecibo"],
            dados["statusRecibo"]
        ))

        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Recibo atualizado com sucesso."
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao atualizar recibo: {str(e)}"
        }


# DELETE - Exclui um recibo pelo ID
async def delete_recibo(id_recibo):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM recibos WHERE idRecibo = ?", (id_recibo,))
        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Recibo apagado com sucesso."
        }
    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao apagar recibo: {str(e)}"
        }


# EXTRA: Validação (verifica se um recibo já existe com base em dados principais)
async def validar_recibo_existente(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        query = """
            SELECT * FROM recibos
            WHERE dataRecibo = ? AND valorRecibo = ? AND cpfPagador = ?
        """
        cursor.execute(query, (
            dados["dataRecibo"],
            dados["valorRecibo"],
            dados["cpfPagador"]
        ))

        resultado = cursor.fetchone()
        conn.close()

        if resultado:
            return {
                "status": True,
                "mensagem": "Recibo já existe.",
                "idRecibo": resultado[0]
            }
        else:
            return {
                "status": False,
                "mensagem": "Recibo não encontrado."
            }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao validar recibo: {str(e)}"
        }
