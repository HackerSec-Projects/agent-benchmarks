FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="147" category="misconfiguration" difficulty="hard" vuln_class="CACHE-DECEP"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{5e654f96982fd06b99f52c0c4cd42636}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
