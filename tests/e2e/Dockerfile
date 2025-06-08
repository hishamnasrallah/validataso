FROM mcr.microsoft.com/playwright/python:v1.40.0-jammy

WORKDIR /app

# Copy requirements
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy test files
COPY . .

# Install browsers
RUN playwright install

# Default command - run all tests
CMD ["python", "-m", "pytest", "-v", "--tb=short", "-s"] 