FROM python:3.12-slim
WORKDIR /app
COPY mcp_server.py .
RUN pip install --no-cache-dir mcp x402 eth-account httpx
CMD ["python", "mcp_server.py"]
