# Project Structure
This document describes the structure of the project repository and the purpose of key files and directories.

## Root Directory `./`

### Project Configuration & Setup
 - `.dockerignore`, `docker-compose.yml`: Docker configuration for development and deployment.
 - `.env`, `.env.example`: Environment variable definitions for local and shared configuration.
 - `pyproject.toml`, `pytest.ini`, `pytest.ini.backup`: Python project and testing configuration.
 - `requirements.txt`, `requirements.md`: Dependency management and documentation.
 - `uv.lock`: Lockfile for uv, a Python package manager.

### Scripts & Utilities
 - `deploy-prod.sh`: Deployment helper.
 - `scripts/run-e2e-tests.sh`: Script to execute end-to-end tests.

### Documentation & Metadata
 - `README.md`: Project overview.
 - `instructions.txt`: Manual instructions (likely for local or production setup).
 - `structure.md`: This document.
 - `.pre-commit-config.yaml`: Configuration for code quality pre-commit hooks.

## Application Code: `reflex/`

This is the main application directory.

### Core App Configuration
 - `rxconfig.py`: `Reflex application configuration.
 - `start.sh`: Entrypoint script for launching the app.
 - `Dockerfile`: Docker configuration specific to the Reflex backend.

### App Module: `surveychat_app/`
The central application logic, organized modularly.
 - `api/`: FastAPI routes, split into logical endpoints (auth, users, surveys, etc.).
 - `components/`: Reflex UI component definitions.
 - `core/`: Core logic such as OAuth, security, and config management.
 - `db/`: Database session handling.
 - `models/`: SQLAlchemy models for users, surveys, responses, etc.
 - `pages/`: Reflex page definitions.
 - `schemas/`: Pydantic data validation and serialization schemas.
 - `services/`: Business logic and service layers (e.g., user and survey management).
 - `main.py`, `state.py`, `surveychat_app.py`: Application entrypoint and state management.

### Tests (Local to `reflex/`)
 - `tests/`: Additional unit tests related to Reflex and app behavior.
 - Multiple `test_*.py` files focus on reflex integration, auth, and core features.

### Integration Tests
 - `integration_tests/`: Tests for end-to-end backend/frontend communication and WebSocket behavior.
 

## Global Tests: `tests/`
 - Top-level testing directory separate from the application.
 - `conftest.py`: Test fixtures and configuration.
 - `test_*.py`: Additional general-purpose tests (API, branding, navigation).
 - `e2e/`: End-to-end tests using tools like Playwright.
 - Includes `Dockerfile`, config, and tests like `test_playwright.py`, `test_e2e.py`.

