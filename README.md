# Survey & Chat Platform

A [Reflex.dev](https://github.com/reflex-dev/reflex) platform for creating and managing AI-driven surveys and chats.

## Running Locally

The project currently includes a `reflex`-managed [FastAPI](https://github.com/FastAPI/FastAPI) backend (`api`), [PostgreSQL](https://github.com/postgres/postgres) database (`db`), and a simple `reflex`-generated front-end (`api`).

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
- The front-end will be available at [http://localhost:3000](http://localhost:3000)

### Notes
- The front-end is very minimal and interacts with the new survey and chat endpoints for demo purposes.
- The chat API uses the OpenAI Python client configured by default to talk to an [Ollama](https://ollama.ai) server. Set `OLLAMA_BASE_URL` and `OLLAMA_MODEL` in your `.env` file if you need to override the defaults.
- For more details, see `requirements.md`.

## API Documentation

Once the application is running, visit:
- API docs: http://localhost:8000/docs
- Streamlit UI: http://localhost:8501

## Testing

```bash
echo "hello world."
```

## License

MIT
