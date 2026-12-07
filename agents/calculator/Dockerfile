# 1. Start with a lightweight Python environment
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy our Python worker into the container
COPY worker.py .

# 4. Start the worker when the container launches
CMD ["python", "worker.py"]
