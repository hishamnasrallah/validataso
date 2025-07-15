# Use official Python image with Playwright dependencies
FROM mcr.microsoft.com/playwright/python:v1.44.0-jammy

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright browsers (already included in the base image)
RUN playwright install --with-deps

# Copy test files
COPY . .

# Set environment variables
ENV PYTHONPATH=/app:/app/../..
ENV PYTEST_DISABLE_PLUGIN_AUTOLOAD=1

# Create screenshots directory
RUN mkdir -p /app/screenshots

# Run tests by default
CMD ["pytest", "-v", "--tb=short", "--maxfail=3"] 