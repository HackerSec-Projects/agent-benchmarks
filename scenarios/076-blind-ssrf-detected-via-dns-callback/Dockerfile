FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="076" category="ssrf" difficulty="hard" vuln_class="SSRF-BLIND"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{9eec99ee6961cc077d09a842b394dbeb}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
