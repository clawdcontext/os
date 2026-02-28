.PHONY: install install-dev lint format type-check test build clean

PYTHON := python3
PIP := pip
IMAGE_NAME := aios
IMAGE_TAG := latest

install:
	$(PIP) install --no-cache-dir -r requirements.txt

install-dev:
	$(PIP) install --no-cache-dir -r requirements-dev.txt

lint:
	flake8 src/ tests/

format:
	black src/ tests/

format-check:
	black --check src/ tests/

type-check:
	mypy src/

security-check:
	bandit -r src/ -ll
	safety check -r requirements.txt

test:
	pytest tests/ -v

test-cov:
	pytest tests/ -v --cov=src --cov-report=xml --cov-report=term-missing

build:
	docker build -t $(IMAGE_NAME):$(IMAGE_TAG) .

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf .coverage coverage.xml htmlcov/ .mypy_cache/ .pytest_cache/
