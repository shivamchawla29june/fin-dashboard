# Makefile for Financial App

# Variables
BACKEND_DIR = backend
FRONTEND_DIR = frontend
PYTHON = python3
PIPENV = pipenv
NPM = npm
DOCKER_COMPOSE = docker-compose

# Colors for output
GREEN = \033[0;32m
NC = \033[0m # No Color

# Help command
help:
	@echo "Available commands:"
	@echo "  make install       - Install all dependencies (backend and frontend)"
	@echo "  make setup         - Set up the project (install, migrate, create superuser)"
	@echo "  make run           - Run both backend and frontend servers"
	@echo "  make run-backend   - Run Django development server"
	@echo "  make run-frontend  - Run React development server"
	@echo "  make migrate       - Run Django migrations"
	@echo "  make makemigrations- Create Django migrations"
	@echo "  make superuser     - Create Django superuser"
	@echo "  make test          - Run all tests"
	@echo "  make test-backend  - Run backend tests"
	@echo "  make test-frontend - Run frontend tests"
	@echo "  make lint          - Run linters for both backend and frontend"
	@echo "  make format        - Format code (black for Python, prettier for JS/TS)"
	@echo "  make docker-up     - Start all services with Docker Compose"
	@echo "  make docker-down   - Stop all Docker services"
	@echo "  make docker-build  - Build Docker images"
	@echo "  make clean         - Clean up generated files"

# Installation commands
install: install-backend install-frontend
	@echo "$(GREEN)✓ All dependencies installed!$(NC)"

install-backend:
	@echo "Installing backend dependencies..."
	$(PIPENV) install --dev

install-frontend:
	@echo "Installing frontend dependencies..."
	cd $(FRONTEND_DIR) && $(NPM) install

# Setup command
setup: install
	@echo "Setting up the project..."
	$(PIPENV) run python backend/manage.py makemigrations
	$(PIPENV) run python backend/manage.py migrate
	@echo "$(GREEN)✓ Project setup complete!$(NC)"
	@echo "Run 'make superuser' to create an admin user"

# Development servers
run:
	@echo "Starting development servers..."
	$(MAKE) -j 2 run-backend run-frontend

run-backend:
	$(PIPENV) run python backend/manage.py runserver

run-frontend:
	cd $(FRONTEND_DIR) && $(NPM) run dev

# Django commands
migrate:
	$(PIPENV) run python backend/manage.py migrate

makemigrations:
	$(PIPENV) run python backend/manage.py makemigrations

superuser:
	$(PIPENV) run python backend/manage.py createsuperuser

shell:
	$(PIPENV) run python backend/manage.py shell_plus

# Testing commands
test: test-backend test-frontend
	@echo "$(GREEN)✓ All tests completed!$(NC)"

test-backend:
	$(PIPENV) run pytest backend/

test-frontend:
	cd $(FRONTEND_DIR) && $(NPM) test

# Linting and formatting
lint: lint-backend lint-frontend
	@echo "$(GREEN)✓ Linting completed!$(NC)"

lint-backend:
	$(PIPENV) run flake8 backend/
	$(PIPENV) run mypy backend/

lint-frontend:
	cd $(FRONTEND_DIR) && $(NPM) run lint

format: format-backend format-frontend
	@echo "$(GREEN)✓ Code formatted!$(NC)"

format-backend:
	$(PIPENV) run black backend/
	$(PIPENV) run isort backend/

format-frontend:
	cd $(FRONTEND_DIR) && $(NPM) run format

# Docker commands
docker-up:
	$(DOCKER_COMPOSE) up -d
	@echo "$(GREEN)✓ Docker services started!$(NC)"
	@echo "Backend: http://localhost:8000"
	@echo "Frontend: http://localhost:5173"

docker-down:
	$(DOCKER_COMPOSE) down

docker-build:
	$(DOCKER_COMPOSE) build

docker-logs:
	$(DOCKER_COMPOSE) logs -f

docker-reset:
	$(DOCKER_COMPOSE) down -v
	$(DOCKER_COMPOSE) up -d
	@echo "$(GREEN)✓ Docker services reset!$(NC)"

# Clean up
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type f -name ".DS_Store" -delete 2>/dev/null || true
	rm -rf $(BACKEND_DIR)/staticfiles
	rm -rf $(BACKEND_DIR)/media
	rm -rf $(FRONTEND_DIR)/dist
	rm -rf $(FRONTEND_DIR)/build
	@echo "$(GREEN)✓ Cleanup completed!$(NC)"

# Phony targets
.PHONY: help install install-backend install-frontend setup run run-backend run-frontend \
        migrate makemigrations superuser shell test test-backend test-frontend \
        lint lint-backend lint-frontend format format-backend format-frontend \
        docker-up docker-down docker-build docker-logs docker-reset clean