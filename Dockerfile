FROM python:3.11-slim AS base

LABEL org.opencontainers.image.title="AI-Powered OS"
LABEL org.opencontainers.image.description="AI-powered operating system runtime"
LABEL org.opencontainers.image.source="https://github.com/clawdcontext/os"

WORKDIR /app

# Install OS-level dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        libgomp1 && \
    rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ ./src/

ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

# Non-root user for security
RUN useradd -m -u 1001 aios
USER aios

CMD ["python", "-m", "src"]
