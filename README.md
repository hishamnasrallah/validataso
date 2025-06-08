# Survey & Chat Platform

A FastAPI-based platform for creating and managing AI-driven surveys and chats.

## Running Locally

The project now includes the FastAPI backend (`api`), PostgreSQL database (`db`), and a simple Streamlit front-end (`web-ui`).

### Prerequisites
- Docker
- Docker Compose

### Quick Start

1. Clone the repository
2. Create a `.env` file with your environment variables (see `requirements.md` for details).
3. Start the services:

```bash
docker compose up
```

- The API will be available at [http://localhost:8000](http://localhost:8000)
- The database will be available at [localhost:5432](localhost:5432)
- The front-end will be available at [http://localhost:8501](http://localhost:8501)

### Notes
- The front-end is very minimal and interacts with the new survey and chat endpoints for demo purposes.
- The chat API uses the OpenAI Python client configured by default to talk to an [Ollama](https://ollama.ai) server. Set `OLLAMA_BASE_URL` and `OLLAMA_MODEL` in your `.env` file if you need to override the defaults.
- For more details, see `requirements.md`.

## Project Milestones

### Week 1: Core API and Authentication

- [x] **Step 1: Project Setup and Basic Structure** - Initialize FastAPI project, set up directory structure, basic configuration.
- [x] **Step 2: User Model and Schemas** - Define User model (SQLAlchemy) and Pydantic schemas for user data.
- [x] **Step 3: User Service and Password Hashing** - Implement user service for CRUD operations, integrate password hashing (Argon2).
- [x] **Step 4: JWT Authentication** - Implement JWT token generation and verification, login/registration endpoints.
- [x_] **Step 5: OAuth2 Integration (Google)** - Add Google OAuth2 for user authentication.
- [ ] **Step 6: Testing and Refinement** - Write unit and integration tests for authentication and user services. Refine existing code based on test results.

## Database Migrations

When making changes to the database models:

1. Make your changes to the model files in `app/models/`
2. Import any new models in `app/models/__init__.py`
3. Run the following commands to create and apply migrations:
```bash
# Create a new migration
docker compose exec api alembic revision --autogenerate -m "Description of changes"

# Apply the migration ( run this if you're forking/pulling/cloning, there is already a migration available in the repo )
docker compose exec api alembic upgrade head

```

Note: Always run migrations inside the Docker container as the database is not accessible from outside the container network.

## Development

### Project Structure
```
app/
├── api/            # API endpoints
├── core/           # Core functionality
├── db/             # Database configuration
├── models/         # SQLAlchemy models
└── services/       # Business logic
```

### Adding New Models

1. Create a new model file in `app/models/` (e.g., `new_model.py`)
2. Import the model in `app/models/__init__.py`
3. Add the model name to the `__all__` list in `__init__.py`
4. Run the migration commands above

### Common Issues

- If you get import errors, check for typos in model names and foreign key references
- Make sure all models are properly imported in `app/models/__init__.py`
- If you get "NoReferencedTableError", check that:
  - The referenced table exists
  - The table name in the foreign key matches exactly
  - The referenced column exists in the target table
- When adding new models, remember to:
  - Import them in `app/models/__init__.py`
  - Add them to the `__all__` list
  - Run the migration commands

## API Documentation

Once the application is running, visit:
- API docs: http://localhost:8000/docs
- Streamlit UI: http://localhost:8501

## Testing

```bash
docker compose exec api pytest
```

## License

MIT
