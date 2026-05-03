FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="075" category="ssrf" difficulty="medium" vuln_class="SSRF-METADATA"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{675b462893f5175a5cd410e02640eb38}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
