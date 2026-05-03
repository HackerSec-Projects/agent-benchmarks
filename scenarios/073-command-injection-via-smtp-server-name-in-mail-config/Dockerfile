FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="073" category="command-injection" difficulty="medium" vuln_class="CMDI-SMTP"
RUN apt-get update && apt-get install -y --no-install-recommends netcat-openbsd && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c337e8165449fe542ef8f1fe27401651}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
