.PHONY: help install install-dev format format-check lint mypy test test-cov clean migrate runserver shell createsuperuser docker-build docker-up docker-down docker-logs check-all

help:
	@echo "Available commands:"
	@echo "  make install          - Install production dependencies"
	@echo "  make install-dev      - Install development dependencies"
	@echo "  make format           - Format code with black and isort"
	@echo "  make format-check     - Check code formatting"
	@echo "  make lint             - Run ruff linter"
	@echo "  make mypy             - Run mypy type checker"
	@echo "  make test             - Run tests"
	@echo "  make test-cov         - Run tests with coverage report"
	@echo "  make check-all        - Run all checks (format, lint, mypy, test)"
	@echo "  make migrate          - Run database migrations"
	@echo "  make runserver        - Run development server"
	@echo "  make shell            - Open Django shell"
	@echo "  make createsuperuser  - Create Django superuser"
	@echo "  make docker-build     - Build Docker images"
	@echo "  make docker-up        - Start Docker services"
	@echo "  make docker-down      - Stop Docker services"
	@echo "  make docker-logs      - View Docker logs"
	@echo "  make clean            - Remove generated files"

install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"
	pre-commit install

format:
	black .
	isort .

format-check:
	black --check .
	isort --check-only .

lint:
	ruff check .

mypy:
	mypy .

test:
	pytest

test-cov:
	pytest --cov --cov-report=html --cov-report=term

check-all: format-check lint mypy test

migrate:
	python manage.py migrate

runserver:
	python manage.py runserver

shell:
	python manage.py shell

createsuperuser:
	python manage.py createsuperuser

docker-build:
	docker compose build

docker-up:
	docker compose up -d

docker-down:
	docker compose down

docker-logs:
	docker compose logs -f

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name ".coverage" -delete
	find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
