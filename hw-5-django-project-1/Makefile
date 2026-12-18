.DEFAULT_GOAL := help
PYTHON ?= python3
VENV := .venv
VENV_PYTHON := $(VENV)/bin/python
MANAGE := $(VENV_PYTHON) backend/manage.py

.PHONY: help env venv install install_requirements freeze \
        db-up db-down db-logs db-status setup makemigrations migrate \
        showmigrations check test schema createsuperuser run

help:
	@echo "make setup           - install, start PostgreSQL and migrate"
	@echo "make run             - run Django server"
	@echo "make createsuperuser - create an admin user"
	@echo "make test            - run Django tests using PostgreSQL"
	@echo "make check           - check Django and migration consistency"
	@echo "make schema          - validate the OpenAPI schema"
	@echo "make db-down         - stop PostgreSQL (preserve data)"

env:
	@test -f .env || cp .env.example .env

venv:
	@test -x $(VENV_PYTHON) || $(PYTHON) -m venv $(VENV)

install install_requirements: venv
	$(VENV_PYTHON) -m pip install -r requirements.txt

freeze: venv
	$(VENV_PYTHON) -m pip freeze > requirements.txt

db-up: env
	bash storage/start.sh

db-down: env
	docker compose down

db-status: env
	docker compose ps

db-logs: env
	docker compose logs db

setup: env install
	$(MAKE) db-up
	$(MAKE) migrate

makemigrations: env
	$(MANAGE) makemigrations

migrate: env
	$(MANAGE) migrate

showmigrations: env
	$(MANAGE) showmigrations

check: env
	$(MANAGE) check
	$(MANAGE) makemigrations --check --dry-run

test: env
	$(MANAGE) test posts

schema: env
	$(MANAGE) spectacular --validate --fail-on-warn --file /dev/null

createsuperuser: env
	$(MANAGE) createsuperuser

run: env
	$(MANAGE) runserver 127.0.0.1:8000
