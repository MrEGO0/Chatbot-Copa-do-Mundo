# API HTTP com limites e respostas JSON padronizadas.
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from openai import RateLimitError, APITimeoutError, APIError
from config import ORIGINS
from security.validators import validate, suspicious
from prompts.system_prompt import REFUSAL
from services.ai_service import answer

def create_app():
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = 100000
    CORS(app, resources={r'/chat': {'origins': ORIGINS}, r'/health': {'origins': ORIGINS}}, methods=["GET", "POST", "OPTIONS"])
    print("CORS",ORIGINS)
    # Limites locais por processo; produção distribuída requer armazenamento compartilhado.
    limiter = Limiter(get_remote_address, app=app, storage_uri='memory://')
    def error(message, status): return jsonify(ok=False, error=message), status
    @app.get('/health')
    def health(): return jsonify(ok=True, status='online')
    @app.post('/chat')
    @limiter.limit('10/minute; 100/day')
    def chat():
        try: message, history = validate(request.get_json(silent=True))
        except ValueError as exc: return error(str(exc), 400)
        if suspicious(message): return jsonify(ok=True, reply=REFUSAL)
        try: return jsonify(ok=True, reply=answer(message, history))
        except RateLimitError: return error('Limite do provedor atingido. Tente novamente.', 429)
        except APITimeoutError: return error('A IA demorou para responder.', 504)
        except APIError: return error('Provedor temporariamente indisponível.', 503)
        except Exception: return error('Serviço temporariamente indisponível.', 503)
    @app.errorhandler(429)
    def limited(_): return error('Muitas perguntas. Aguarde um pouco.', 429)
    @app.errorhandler(413)
    def large(_): return error('Requisição muito grande.', 413)
    return app

app = create_app()
