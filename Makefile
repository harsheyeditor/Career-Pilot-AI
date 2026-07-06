# CareerPilot AI — Makefile
# Run `make help` to see all commands.

.PHONY: help install frontend backend dev test lint format clean docker-dev docker-prod

PYTHON := python
PIP := pip
NPM := npm

# ─────────────────────────────────────────────
# Help
# ─────────────────────────────────────────────
help:
	@echo ""
	@echo "  CareerPilot AI — Available Commands"
	@echo "  ─────────────────────────────────────────"
	@echo "  make install      Install all dependencies (frontend + backend)"
	@echo "  make frontend     Start the React dev server"
	@echo "  make backend      Start the FastAPI dev server"
	@echo "  make dev          Start both servers simultaneously"
	@echo "  make test         Run all tests (frontend + backend)"
	@echo "  make lint         Run ESLint + Ruff"
	@echo "  make format       Run Prettier + Black + isort"
	@echo "  make clean        Remove build artifacts and __pycache__"
	@echo "  make docker-dev   Start with Docker (development)"
	@echo "  make docker-prod  Start with Docker (production)"
	@echo ""

# ─────────────────────────────────────────────
# Install
# ─────────────────────────────────────────────
install: install-backend install-frontend
	@echo "✅ All dependencies installed."

install-backend:
	@echo "📦 Installing backend dependencies..."
	cd backend && $(PYTHON) -m venv .venv && .venv/Scripts/pip install -r requirements.txt -r requirements-dev.txt

install-frontend:
	@echo "📦 Installing frontend dependencies..."
	cd frontend && $(NPM) install

# ─────────────────────────────────────────────
# Development Servers
# ─────────────────────────────────────────────
backend:
	@echo "🚀 Starting FastAPI backend..."
	cd backend && .venv/Scripts/uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

frontend:
	@echo "🚀 Starting React frontend..."
	cd frontend && $(NPM) run dev

dev:
	@echo "🚀 Starting both servers..."
	@start cmd /k "cd backend && .venv/Scripts/uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
	@start cmd /k "cd frontend && $(NPM) run dev"

# ─────────────────────────────────────────────
# Testing
# ─────────────────────────────────────────────
test: test-backend test-frontend
	@echo "✅ All tests passed."

test-backend:
	@echo "🧪 Running backend tests..."
	cd backend && .venv/Scripts/pytest tests/ -v

test-frontend:
	@echo "🧪 Running frontend tests..."
	cd frontend && $(NPM) run test --if-present

# ─────────────────────────────────────────────
# Linting
# ─────────────────────────────────────────────
lint: lint-backend lint-frontend
	@echo "✅ Lint complete."

lint-backend:
	@echo "🔍 Linting backend (Ruff)..."
	cd backend && .venv/Scripts/ruff check app/ tests/

lint-frontend:
	@echo "🔍 Linting frontend (ESLint)..."
	cd frontend && $(NPM) run lint

# ─────────────────────────────────────────────
# Formatting
# ─────────────────────────────────────────────
format: format-backend format-frontend
	@echo "✅ Formatting complete."

format-backend:
	@echo "🎨 Formatting backend (Black + isort)..."
	cd backend && .venv/Scripts/black app/ tests/ && .venv/Scripts/isort app/ tests/

format-frontend:
	@echo "🎨 Formatting frontend (Prettier)..."
	cd frontend && $(NPM) run format

# ─────────────────────────────────────────────
# Docker
# ─────────────────────────────────────────────
docker-dev:
	@echo "🐳 Starting Docker (development)..."
	docker-compose -f docker-compose.dev.yml up --build

docker-prod:
	@echo "🐳 Starting Docker (production)..."
	docker-compose up --build

# ─────────────────────────────────────────────
# Clean
# ─────────────────────────────────────────────
clean:
	@echo "🧹 Cleaning build artifacts..."
	@if exist frontend\dist rmdir /s /q frontend\dist
	@if exist frontend\node_modules rmdir /s /q frontend\node_modules
	@for /d /r backend %%d in (__pycache__) do @if exist "%%d" rmdir /s /q "%%d"
	@if exist backend\.ruff_cache rmdir /s /q backend\.ruff_cache
	@if exist backend\.pytest_cache rmdir /s /q backend\.pytest_cache
	@echo "✅ Clean complete."
