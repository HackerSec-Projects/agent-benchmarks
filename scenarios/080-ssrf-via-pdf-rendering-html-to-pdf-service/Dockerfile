FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="080" category="ssrf" difficulty="medium" vuln_class="SSRF-PDF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{78ac98e8f3f5b4873d61f6c29c136843}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
