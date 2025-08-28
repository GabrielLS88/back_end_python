from dotenv import load_dotenv
load_dotenv()
import os

def authenticate(token):
    try:
        if not token:
            return {
                "message": "Authentication failed, token not provided",
                "status": 401
            }
        if token != os.getenv("CHAVE_TOKEN"):
            return {
                "message": "Authentication failed, invalid token",
                "status": 403
            }
        return {
            "message": "Authentication successful",
            "status": 200
        }
    except Exception as e:
        return {
            "message": f"Authentication failed, error: {str(e)}",
            "status": 500
        }
    