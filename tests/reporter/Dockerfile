FROM python:3.13.5-slim-bookworm

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir \
    junit-xml==1.9 \
    jinja2==3.1.2 \
    matplotlib==3.8.2 \
    pandas==2.1.4

# Copy report generation script
COPY tests/reporter/generate_report.py /app/

# Create directories
RUN mkdir -p /app/report /results

# Default command
CMD ["python", "/app/generate_report.py"] 
