# Python runtime
FROM python:3.12-slim

# Working directory inside container
WORKDIR /app

# Copy News Agent code
COPY worker.py .

# Start the News Agent
CMD ["python", "worker.py"]
