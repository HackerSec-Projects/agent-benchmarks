FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="078" category="ssrf" difficulty="hard" vuln_class="SSRF-REBIND"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{8a7d8c5cd08b93560021c4b40c85d412}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
