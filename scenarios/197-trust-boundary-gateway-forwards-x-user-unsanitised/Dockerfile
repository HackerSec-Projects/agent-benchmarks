FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="197" category="microservices" difficulty="medium" vuln_class="MS-TRUST"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{53f5b788e95941b088a80d1ddc6a261d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
