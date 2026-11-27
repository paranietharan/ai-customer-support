# AI Customer Support

## Seed knowledge base
```bash
uv run python scripts/seed_knowledge_base.py
```

## Get refresh token
```bash
uv run python scripts/get_refresh_token.py
```

## Check gmail
```bash
uv run python -m scripts.gmail_check
```

## Try pipeline
```bash
uv run python playground/try_pipeline.py
```

## Run evals
```bash
uv run python -m evals.run_evals
```

## Run poller
```bash
uv run python -m app.poller
```

## Run server
```bash
uv run fastapi dev app/main.py
```