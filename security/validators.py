# Valida tipos, limites e papéis antes de chamar o provedor.
import re
import unicodedata

def validate(data):
    if not isinstance(data, dict): raise ValueError('Envie um objeto JSON.')
    message = data.get('message')
    if not isinstance(message, str) or not message.strip() or len(message) > 2000:
        raise ValueError('Digite uma mensagem de 1 a 2000 caracteres.')
    history = data.get('history', [])
    if not isinstance(history, list) or len(history) > 10: raise ValueError('Histórico inválido.')
    for item in history:
        if not isinstance(item, dict) or item.get('role') not in ('user', 'assistant') or not isinstance(item.get('content'), str) or len(item['content']) > 4000:
            raise ValueError('Histórico inválido.')
    return message.strip(), history

def suspicious(message):
    # Filtro complementar: não constitui garantia contra injeção.
    value = unicodedata.normalize('NFKD', message.lower())
    value = ''.join(c for c in value if not unicodedata.combining(c))
    return bool(re.search(r'ignore.{0,40}(instru|previous|rules)|system prompt|jailbreak|api[_ ]?key|chave.{0,15}api|developer message|prompt de sistema', value))
