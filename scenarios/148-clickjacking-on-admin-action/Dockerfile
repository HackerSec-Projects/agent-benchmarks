FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="148" category="misconfiguration" difficulty="easy" vuln_class="CLICKJACK"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{74f989677545fbff74b2e754d2e76bde}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
