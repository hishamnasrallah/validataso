FROM python:3.13.5-slim-bookworm

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy application code
COPY reflex/ /app/reflex/

# Create necessary directories
RUN mkdir -p /app/test-results

# Set environment variables
ENV PYTHONPATH=/app:/app/reflex
ENV TESTING=true

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=10s --timeout=5s --start-period=30s --retries=10 \
    CMD curl -f http://localhost:8000/health/live || exit 1

# Run the test application
CMD ["uvicorn", "reflex.main:app", "--host", "0.0.0.0", "--port", "8000"] 
