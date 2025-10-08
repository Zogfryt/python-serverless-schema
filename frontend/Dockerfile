FROM python:3.13-slim-trixie as builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY ./code ./code
COPY ./pyproject.toml ./pyproject.toml

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --no-dev --compile-bytecode

FROM python:3.13-slim-trixie as runner

RUN useradd --create-home appuser 
USER appuser

COPY --from=builder --chown=appuser:appuser /app /app
ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

CMD ["streamlit", "run", "/app/code/main.py", "--server.port=8501", "--server.address=0.0.0.0"]