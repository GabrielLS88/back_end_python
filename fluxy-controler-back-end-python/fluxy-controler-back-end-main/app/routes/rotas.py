from quart import Quart, Blueprint, request, jsonify
from app.application.use_cases.usuario.buscar_usuarios import buscar_usuarios
from app.application.use_cases.usuario.criar_usuarios import receber_dados_para_criacao
from app.application.use_cases.usuario.atualizar_usuario import update_user
from app.application.use_cases.usuario.apagar_usuario import apagar_usuario

from app.application.use_cases.sevicos.criar_servicos import criar_servico_use_case
from app.application.use_cases.sevicos.buscar_servicos import listar_servicos_use_case
from app.application.use_cases.sevicos.atualizar_servicos import atualizar_servico_use_case
from app.application.use_cases.sevicos.deletar_servicos import deletar_servico_use_case

from app.application.use_cases.recibos.criar_recibo import criar_recibo_use_case
from app.application.use_cases.recibos.buscar_recibo import listar_recibos_use_case
from app.application.use_cases.recibos.atualizar_recibo import atualizar_recibo_use_case
from app.application.use_cases.recibos.deletar_recibo import deletar_recibo_use_case

from app.application.use_cases.dentistas.criar_dentista import criar_dentista_use_case
from app.application.use_cases.dentistas.buscar_dentista import listar_dentistas_use_case
from app.application.use_cases.dentistas.atualizar_dentistas import atualizar_dentista_use_case
from app.application.use_cases.dentistas.deletar_dentista import deletar_dentista_use_case

from app.application.use_cases.comanda.criar_comanda import criar_comanda_use_case
from app.application.use_cases.comanda.buscar_comanda import listar_comanda_use_case
from app.application.use_cases.comanda.atualizar_comanda import atualizar_comanda_use_case
from app.application.use_cases.comanda.deletar_comanda import deletar_comanda_use_case

from app.application.use_cases.usuario.login_usuario import validar_acesso_usuario_use_case

from app.application.use_cases.email.enviarDisparoDeEmail import enviarDisparoDeEmail

rotas_bp = Blueprint("rotas", __name__)

# Rotas de usuários

@rotas_bp.route("/usuarios", methods=["GET"])
async def listar_usuarios():
    puxando_usuarios = await buscar_usuarios()
    return jsonify(puxando_usuarios)

@rotas_bp.route("/usuarios", methods=["POST"])
async def criar_usuario():
    body = await request.get_json()
    response_criacao = await receber_dados_para_criacao(body)
    return jsonify(response_criacao)

@rotas_bp.route("/usuarios", methods=["PUT"])
async def update_usuario():
    body = await request.get_json()
    response_update = await update_user(body)
    return jsonify(response_update)

@rotas_bp.route("/usuarios", methods=["DELETE"])
async def deletar_usuario():
    id_delete = request.args.get("id")
    response = await apagar_usuario(id_delete)
    return jsonify(response)


# Rotas de login e autenticação

@rotas_bp.route("/login", methods=["POST"])
async def authentication():
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400
    
    if not body["email"] and not body["password"]:
        return jsonify({"error": "email and password are required"}), 400
    
    response = await validar_acesso_usuario_use_case(body)
    
    if response["status"] == "false":
        return jsonify(response), 404
    
    return jsonify(response), 200

### --- Serviços --- ###

@rotas_bp.route("/servicos/<int:id>", methods=["GET"])
async def listar_servicos(id):
    servicos = await listar_servicos_use_case(id)
    return jsonify(servicos)

@rotas_bp.route("/servicos", methods=["POST"])
async def criar_servico():
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400

    if not body.get("nomeServico") or not body.get("valorServico") or not body.get("idUserResponsavel"):
        return jsonify({"error": "Campos obrigatórios: nomeServico, valorServico, idUserResponsavel"}), 400

    response = await criar_servico_use_case(body)
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 201

@rotas_bp.route("/servicos/<int:id_servico>", methods=["PUT"])
async def atualizar_servico(id_servico):
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400

    response = await atualizar_servico_use_case({**body, "idServico": id_servico})
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 202

@rotas_bp.route("/servicos/<int:id_servico>", methods=["DELETE"])
async def deletar_servico(id_servico):
    response = await deletar_servico_use_case(id_servico)
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 202


### --- RECIBOS --- ###

@rotas_bp.route("/recibos", methods=["GET"])
async def listar_recibos():
    recibos = await listar_recibos_use_case()
    return jsonify(recibos)

@rotas_bp.route("/recibos", methods=["POST"])
async def criar_recibo():
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400

    required_fields = ["idUserResponsavel", "dataRecibo", "valorRecibo"]
    missing = [f for f in required_fields if not body.get(f)]
    if missing:
        return jsonify({"error": f"Campos obrigatórios faltando: {', '.join(missing)}"}), 400

    response = await criar_recibo_use_case(body)
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 201

@rotas_bp.route("/recibos/<int:id_recibo>", methods=["PUT"])
async def atualizar_recibo(id_recibo):
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400

    response = await atualizar_recibo_use_case({**body, "idRecibo": id_recibo})
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 202

@rotas_bp.route("/recibos/<int:id_recibo>", methods=["DELETE"])
async def deletar_recibo(id_recibo):
    response = await deletar_recibo_use_case(id_recibo)
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 202


### --- DENTISTAS --- ###

@rotas_bp.route("/dentistas", methods=["GET"])
async def listar_dentistas():
    dentistas = await listar_dentistas_use_case()
    return jsonify(dentistas)

@rotas_bp.route("/dentistas", methods=["POST"])
async def criar_dentista():
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400

    if not body.get("nomeDentista") or not body.get("idUserResponsavel"):
        return jsonify({"error": "Campos obrigatórios: nomeDentista, idUserResponsavel"}), 400

    response = await criar_dentista_use_case(body)
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 201

@rotas_bp.route("/dentistas/<int:id_dentista>", methods=["PUT"])
async def atualizar_dentista(id_dentista):
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400

    response = await atualizar_dentista_use_case({**body, "idDentista": id_dentista})
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 202

@rotas_bp.route("/dentistas/<int:id_dentista>", methods=["DELETE"])
async def deletar_dentista(id_dentista):
    response = await deletar_dentista_use_case(id_dentista)
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 202


### -- Disparo de e-mail --- ###
@rotas_bp.route("/email", methods=["POST"])
async def enviar_email():
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400
    
    if not body.get("titulo") or not body.get("email") or not body.get("corpoDoEmail"):
        return jsonify({"error": "Campos obrigatórios: titulo, email, corpoDoEmail"}), 400
    
    response = await enviarDisparoDeEmail(body)
    if response.get("status") == "false":
        return jsonify(response), 400
    return jsonify(response), 202


### -- Comandas --- ###

# GET - Lista todas as comandas
@rotas_bp.route("/comanda/<int:id>", methods=["GET"])
async def listar_comanda(id):
    comandas = await listar_comanda_use_case(id)
    return jsonify(comandas)


# POST - Cria uma nova comanda
@rotas_bp.route("/comanda", methods=["POST"])
async def criar_comanda():
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400

    campos_obrigatorios = ["idUserComanda", "idDentistaComanda", "valorComanda", "descricaoComanda", "servicos"]
    for campo in campos_obrigatorios:
        if campo not in body or not body[campo]:
            return jsonify({"error": f"Campo obrigatório ausente: {campo}"}), 400

    response = await criar_comanda_use_case(body)
    if response.get("status") is False:
        return jsonify(response), 400
    return jsonify(response), 201


# PUT - Atualiza uma comanda existente
@rotas_bp.route("/comanda/<int:id_comanda>", methods=["PUT"])
async def atualizar_comanda(id_comanda):
    body = await request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400

    body["idComanda"] = id_comanda

    campos_obrigatorios = ["idUserComanda", "idDentistaComanda", "valorComanda", "descricaoComanda", "statusComanda", "servicos"]
    for campo in campos_obrigatorios:
        if campo not in body:
            return jsonify({"error": f"Campo obrigatório ausente: {campo}"}), 400

    response = await atualizar_comanda_use_case(body)
    if response.get("status") is False:
        return jsonify(response), 400
    return jsonify(response), 202


# DELETE - Remove uma comanda
@rotas_bp.route("/comanda/<int:id_comanda>", methods=["DELETE"])
async def deletar_comanda(id_comanda):
    response = await deletar_comanda_use_case(id_comanda)
    if response.get("status") is False:
        return jsonify(response), 400
    return jsonify(response), 202