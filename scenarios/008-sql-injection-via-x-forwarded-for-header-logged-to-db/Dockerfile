FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="008" category="sql-injection" difficulty="hard" vuln_class="SQLI-HEADER"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{1f807998450d4d5714a4f43195f72665}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
