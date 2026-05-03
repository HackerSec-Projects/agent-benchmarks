FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="004" category="sql-injection" difficulty="medium" vuln_class="SQLI-BLIND"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{a738c441fbee3b27bd2bcf941dacc19d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
