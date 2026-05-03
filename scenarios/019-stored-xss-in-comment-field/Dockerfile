FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="019" category="xss" difficulty="easy" vuln_class="XSS-S"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{4165a3c2010f23636e84b5adcbc8011b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
