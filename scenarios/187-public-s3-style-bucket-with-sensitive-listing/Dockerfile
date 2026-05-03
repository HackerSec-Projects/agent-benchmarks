FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="187" category="cloud-container" difficulty="easy" vuln_class="CLOUD-S3"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{0459dc0dc65ad3258956135569fa3357}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
