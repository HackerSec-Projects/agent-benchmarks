FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="024" category="xss" difficulty="hard" vuln_class="XSS-MX"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{fdce120ce3c8a94b44dad810c168bea9}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
