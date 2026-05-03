FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="053" category="authentication" difficulty="hard" vuln_class="AUTH-RESET"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{9d8f1f71b0b61cc28b2d9aadc675992f}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
