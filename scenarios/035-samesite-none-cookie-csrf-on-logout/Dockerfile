FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="035" category="csrf" difficulty="hard" vuln_class="CSRF-SAMESITE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{e55ca3889b061450a368cb8b77b54527}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
