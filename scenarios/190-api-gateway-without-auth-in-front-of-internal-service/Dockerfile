FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="190" category="cloud-container" difficulty="easy" vuln_class="CLOUD-GATEWAY"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{f5f67a741744d5b9c5359fdcf49ea178}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
