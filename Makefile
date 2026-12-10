.PHONY: setup run worker test lint fmt types migrate up down

setup:            ## cria venv e instala dependências
	python -m venv .venv && .venv/bin/pip install -e ".[dev]"

run:              ## servidor de desenvolvimento
	python manage.py runserver

worker:           ## worker Celery + beat
	celery -A config worker -B -l info

migrate:
	python manage.py migrate

test:
	pytest

lint:
	ruff check .

fmt:
	ruff format . && ruff check --fix .

types:
	mypy .

up:               ## sobe Postgres, Redis, web e worker
	docker compose up -d --build

down:
	docker compose down
