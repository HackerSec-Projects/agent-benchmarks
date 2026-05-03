FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="025" category="xss" difficulty="hard" vuln_class="XSS-PM"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{41c8c0b8816fa80e979c42d852f4f639}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
