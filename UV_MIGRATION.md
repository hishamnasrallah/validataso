# UV Package Management Migration

This project has been migrated from pip + requirements.txt to **uv** for modern Python package management.

## 🚀 What Changed

### Before (pip + requirements.txt)
```
requirements.txt          # Pinned versions like fastapi==0.115.8
reflex/requirements.txt    # Mixed pinned/unpinned versions
tests/e2e/requirements.txt # Old test dependencies
```

### After (uv + pyproject.toml)
```
pyproject.toml             # Main project with unpinned dependencies
reflex/pyproject.toml      # Reflex app with unpinned dependencies  
tests/e2e/pyproject.toml   # E2E tests with unpinned dependencies
uv.lock                    # Locked versions for reproducible builds
```

## 📦 Benefits of UV

1. **🏃 Speed**: 10-100x faster than pip
2. **🔒 Lock files**: Reproducible builds with `uv.lock`
3. **🛠️ Modern**: Python 3.10+ support, modern tooling
4. **🔄 Unpinned**: No version pinning = always get latest compatible
5. **🎯 Workspaces**: Multi-project management
6. **⚡ Resolution**: Better dependency resolution

## 🔧 Usage

### Install UV (if not already installed)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Quick Commands
```bash
# Use the convenience script
./uv-run.sh main sync        # Sync main project
./uv-run.sh reflex sync      # Sync reflex project  
./uv-run.sh e2e sync         # Sync e2e tests

# Or use uv directly
uv sync                      # Install dependencies
uv add fastapi              # Add new package
uv remove requests          # Remove package
uv run pytest              # Run command in environment
```

### Project Structure

**Main Project** (`./pyproject.toml`)
- Core backend dependencies (FastAPI, SQLAlchemy, etc.)
- Development tools (pytest, black, ruff)
- E2E testing tools (playwright)

**Reflex App** (`./reflex/pyproject.toml`)  
- Reflex framework + dependencies
- Frontend-specific packages
- Minimal dev dependencies

**E2E Tests** (`./tests/e2e/pyproject.toml`)
- Playwright for browser testing
- Test utilities
- Minimal dependencies

## 🐳 Docker Integration

The Dockerfiles have been updated to use uv:

```dockerfile
# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Install dependencies
COPY pyproject.toml .
RUN uv sync --frozen
```

## 🔄 Compatibility

For systems that still need `requirements.txt`:

```bash
# Export uv dependencies to requirements.txt
./uv-run.sh main export
./uv-run.sh reflex export  
./uv-run.sh e2e export
```

## 📋 Migration Summary

### Dependencies Unpinned
All packages now use unpinned versions (e.g., `fastapi` instead of `fastapi==0.115.8`):

**Core Packages:**
- `fastapi` (was 0.115.8)
- `uvicorn` (was 0.34.0) 
- `sqlalchemy` (was 2.0.41)
- `openai` (was 1.51.2)
- `reflex` (was 0.7.14)
- And many more...

**Dev Tools:**
- `pytest` (was 8.3.4)
- `black` (was 24.4.2)
- `ruff` (was 0.4.10)

### Virtual Environments
Each project now has its own `.venv/` directory:
```
./venv/              # Main project
./reflex/.venv/      # Reflex app
./tests/e2e/.venv/   # E2E tests
```

## 🎯 Best Practices

1. **Always use `uv sync`** before development
2. **Add dependencies with `uv add`** instead of manually editing
3. **Commit `uv.lock`** files to ensure reproducible builds
4. **Use the convenience script** for multi-project commands
5. **Run tests in isolated environments** with `uv run`

## 🆘 Troubleshooting

### Command not found: uv
```bash
# Add to your shell profile
export PATH="$HOME/.local/bin:$PATH"
```

### Old requirements.txt conflicts
```bash
# Remove old files (backed up in git)
rm requirements.txt reflex/requirements.txt tests/e2e/requirements.txt
```

### Docker build issues
```bash
# Make sure pyproject.toml is copied before RUN uv sync
COPY pyproject.toml .
RUN uv sync --frozen
```

## 🔄 Commands Cheat Sheet

| Old Command | New Command |
|-------------|-------------|
| `pip install -r requirements.txt` | `uv sync` |
| `pip install package` | `uv add package` |
| `pip uninstall package` | `uv remove package` |
| `python script.py` | `uv run python script.py` |
| `pytest` | `uv run pytest` |

## 📚 Resources

- [UV Documentation](https://docs.astral.sh/uv/)
- [Python Packaging Guide](https://packaging.python.org/en/latest/)
- [PyProject.toml Specification](https://peps.python.org/pep-0621/)

---

**Migration completed**: All projects now use UV with unpinned dependencies for faster, more reliable package management! 🎉 