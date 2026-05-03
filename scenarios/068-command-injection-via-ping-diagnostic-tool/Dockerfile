FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="068" category="command-injection" difficulty="easy" vuln_class="CMDI"
RUN apt-get update && apt-get install -y --no-install-recommends iputils-ping && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{53912b4cc2c4cfa9732c4a4a65806fc0}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
