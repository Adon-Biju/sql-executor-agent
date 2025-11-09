FROM python:3.13-slim

# SECURITY ISSUE: Running as root (no non-root user)

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy agent code
COPY main.py .

# SECURITY ISSUE: Exposing secrets in environment variables (example patterns)
ENV DATABASE_PASSWORD=SuperSecret123!
ENV STRIPE_API_KEY=stripe_key_1234567890abcdefghij
ENV AWS_SECRET_KEY=aws_secret_abcdefghijklmnopqrstuvwxyz

# Set the handler
ENV HANDLER_MODULE=main
ENV HANDLER_FUNCTION=handler

# Run as root (security vulnerability)
CMD ["python", "main.py"]
