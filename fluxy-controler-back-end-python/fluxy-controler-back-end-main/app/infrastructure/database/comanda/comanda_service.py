import os
import sqlite3

def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'fluxy.db')


# GET - Lista todas as comandas com os serviços detalhados
async def get_comanda(id_user):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM comanda WHERE idUserComanda = ?", (id_user,))
        comandas = cursor.fetchall()

        resultado_final = []

        for comanda in comandas:
            idComanda = comanda[0]

            # Verificando o que está na comanda_servicos
            cursor.execute("SELECT * FROM comanda_servicos WHERE idComanda = ?", (idComanda,))
            comanda_servico_raw = cursor.fetchall()
            print(f"\nComanda {idComanda} - Serviços vinculados: {comanda_servico_raw}")

            # Buscando os serviços com detalhes
            cursor.execute("""
                SELECT s.idServico, s.nomeServico, s.valorServico, s.statusServico
                FROM comanda_servicos cs
                JOIN servicos s ON cs.idServico = s.idServico
                WHERE cs.idComanda = ?
            """, (idComanda,))
            servicos = cursor.fetchall()
            print(f"Detalhes dos serviços encontrados: {servicos}")

            servicos_formatados = [
                {
                    "idServico": s[0],
                    "nomeServico": s[1],
                    "valorServico": s[2],
                    "statusServico": s[3]
                }
                for s in servicos
            ]

            resultado_final.append({
                "idComanda": comanda[0],
                "idUserComanda": comanda[1],
                "idDentistaComanda": comanda[2],
                "valorComanda": comanda[3],
                "descricaoComanda": comanda[4],
                "statusComanda": comanda[5],
                "servicos": servicos_formatados
            })

        conn.close()
        return resultado_final

    except Exception as e:
        return {"status": False, "mensagem": f"Erro ao buscar comandas: {str(e)}"}



# CREATE - Cria uma nova comanda e insere os serviços associados
async def create_comanda(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        insert_comanda = """
            INSERT INTO comanda (
                idUserComanda, idDentistaComanda, valorComanda,
                descricaoComanda, statusComanda
            ) VALUES (?, ?, ?, ?, ?)
        """
        cursor.execute(insert_comanda, (
            dados["idUserComanda"],
            dados["idDentistaComanda"],
            dados["valorComanda"],
            dados["descricaoComanda"],
            "ativo"
        ))

        novo_id = cursor.lastrowid

        # Inserindo os serviços na tabela comanda_servicos
        for id_servico in dados["servicos"]:
            cursor.execute("INSERT INTO comanda_servicos (idComanda, idServico) VALUES (?, ?)", (novo_id, id_servico))

        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Comanda criada com sucesso.",
            "id_comanda": novo_id
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao criar comanda: {str(e)}"
        }


# UPDATE - Atualiza dados da comanda e seus serviços
async def update_comanda(dados):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        update = """
            UPDATE comanda SET 
                idUserComanda = ?, idDentistaComanda = ?, valorComanda = ?,
                descricaoComanda = ?, statusComanda = ?
            WHERE idComanda = ?
        """
        cursor.execute(update, (
            dados["idUserComanda"],
            dados["idDentistaComanda"],
            dados["valorComanda"],
            dados["descricaoComanda"],
            dados["statusComanda"],
            dados["idComanda"]
        ))

        # Atualiza os serviços: remove todos e insere novamente
        cursor.execute("DELETE FROM comanda_servicos WHERE idComanda = ?", (dados["idComanda"],))
        for id_servico in dados["servicos"]:
            cursor.execute("INSERT INTO comanda_servicos (idComanda, idServico) VALUES (?, ?)", (dados["idComanda"], id_servico))

        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Comanda atualizada com sucesso."
        }

    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao atualizar comanda: {str(e)}"
        }


# DELETE - Exclui uma comanda e seus serviços
async def delete_comanda(idComanda):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path, timeout=10)
        cursor = conn.cursor()

        # Apaga os serviços vinculados à comanda
        cursor.execute("DELETE FROM comanda_servicos WHERE idComanda = ?", (idComanda,))
        cursor.execute("DELETE FROM comanda WHERE idComanda = ?", (idComanda,))

        conn.commit()
        conn.close()

        return {
            "status": True,
            "mensagem": "Comanda apagada com sucesso."
        }
    except Exception as e:
        return {
            "status": False,
            "mensagem": f"Erro ao apagar comanda: {str(e)}"
        }
