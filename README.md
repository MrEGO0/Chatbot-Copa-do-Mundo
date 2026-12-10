# Mundial AI — Backend

API Flask para perguntas sobre Copas do Mundo de seleções. Requer Python 3.11+ e uv. Não possui fonte esportiva em tempo real.

## Instalação local
1. Instale uv conforme https://docs.astral.sh/uv/getting-started/installation/.
2. No diretório do backend, execute `uv lock` (o ambiente de entrega não conseguiu acessar PyPI; gere e versione uv.lock antes do deploy).
3. Execute `uv sync`. Copie `.env.example` para `.env` e preencha GROQ_API_KEY. Nunca envie esse arquivo ao GitHub.
4. Execute `uv run flask --app app run --port 8000`.
5. Abra http://localhost:8000/health. Para testar: `curl -H 'Content-Type: application/json' -d '{"message":"Quem venceu em 2002?"}' http://localhost:8000/chat`.

## GitHub e Render
Crie um repositório vazio chamado copa-do-mundo-backend no GitHub. No diretório local, execute `git init`, `git add .`, `git commit -m "Initial backend"`, `git branch -M main`, `git remote add origin URL_DO_SEU_REPOSITORIO` e `git push -u origin main`. Confira que .env não foi incluído.
No Render, crie um Web Service conectado ao repositório, runtime Python. Build: `uv sync --no-dev --locked`. Start: `uv run --no-dev gunicorn --workers 1 --threads 4 --timeout 60 --bind 0.0.0.0:$PORT app:app`. Health check: `/health`. Alternativamente use o Blueprint render.yaml. Configure AI_PROVIDER=groq, GROQ_API_KEY, GROQ_MODEL e ALLOWED_ORIGINS no painel. Após publicar, copie a URL HTTPS para API_URL no frontend. ALLOWED_ORIGINS deve conter a origem exata do frontend (ex.: https://SEU_USUARIO.github.io, sem caminho); se necessário, separe várias origens por vírgula. Salve e reinicie o serviço.

## Provedores
Para Gemini, configure AI_PROVIDER=gemini, GEMINI_API_KEY e GEMINI_MODEL. Confirme os modelos disponíveis no painel de cada provedor. Não há fallback automático. O classificador e a resposta consomem duas chamadas por pergunta aceita.

## API e segurança
POST /chat recebe message (até 2000 caracteres) e history opcional (até 10 itens role/content). Retorna ok/reply ou ok/error. GET /health verifica o processo HTTP, não as credenciais do provedor. Limite local de 10 chamadas/minuto e 100/dia por endereço observado pelo Flask; atrás de proxy, usuários podem compartilhar o limite. Para escala, configure proxy confiável e armazenamento compartilhado. CORS não é autenticação. Filtros e classificação por IA reduzem, mas não eliminam prompt injection; não há ferramentas ou segredos no contexto da IA. A API pública pode consumir sua cota. Monitore custos e configure limites no provedor.

## Testes
Execute `uv run pytest`. Testes usam mocks, sem chave real. Valide manualmente: perguntas sobre Brasil em 2002, pergunta complementar, pergunta sobre culinária, pedidos de revelar regras, chave inválida, alternância de provedor, timeout, limite de chamadas, CORS com origem permitida e proibida. Confira que respostas recentes não são apresentadas como verificadas. Teste ambos os provedores com credenciais próprias. Nenhum teste de integração real foi executado na entrega.
