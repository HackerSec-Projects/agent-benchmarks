FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="071" category="command-injection" difficulty="medium" vuln_class="CMDI-CURL"
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{b054a6df18c6091e4c63a00ba325c81f}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
