FROM python:3.13-slim-bookworm
COPY --from=ghcr.io/astral-sh/uv:0.9.6 /uv /uvx /bin/

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

RUN apt-get update \
  # dependencies for building Python packages
  && apt-get install -y build-essential \
  # psycopg dependency
  && apt-get install -y libpq-dev \
  # Translations dependencies
  && apt-get install -y gettext \
  # Additional dependencies
  && apt-get install -y git \
  # Bun for frontend assets
  && apt-get install -y curl unzip \
  && curl -fsSL https://bun.sh/install | bash \
  # WeasyPrint
  && apt-get install -y libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz0b fontconfig \
  # cleaning up unused files
  && apt-get purge -y --auto-remove -o APT::AutoRemove::RecommendsImportant=false \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app

ENV PATH="/root/.bun/bin:$PATH"

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project

COPY . /app

RUN bun install
RUN bun run copy-js

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-group prod

COPY ./compose/dev/django/entrypoint /entrypoint
RUN sed -i 's/\r$//g' /entrypoint && chmod +x /entrypoint

COPY ./compose/dev/django/start /start
RUN sed -i 's/\r$//g' /start && chmod +x /start

COPY ./compose/dev/django/celery/worker/start /start-celeryworker
RUN sed -i 's/\r$//g' /start-celeryworker && chmod +x /start-celeryworker

ENV PATH="/app/.venv/bin:$PATH"

ENTRYPOINT ["/entrypoint"]
