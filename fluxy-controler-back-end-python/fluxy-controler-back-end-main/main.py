from quart import Quart, request, jsonify
from quart_cors import cors
from app.routes.rotas import rotas_bp
from app.infrastructure.midiaware.authentication import authenticate

from dotenv import load_dotenv
load_dotenv()
import os
import asyncio

app = Quart(__name__)
app = cors(
    app,
    allow_origin=["*"],  # Permite somente requisições dessa origem
    allow_methods=["GET", "POST","PUT","DELETE", "OPTIONS"],  # Métodos permitidos
    allow_headers=["Authorization", "Content-Type"],  # Cabeçalhos permitidos
)

@app.before_request
async def before_request():
    if request.method == "OPTIONS":
        return "", 204
    token = request.headers.get("Authorization")
    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(None, authenticate, token)
    if response["status"] != 200:
        return jsonify({"message": response["message"]}), response["status"]

app.register_blueprint(rotas_bp, url_prefix="/fluxy")

if __name__ == "__main__":
    port = int(os.getenv("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
