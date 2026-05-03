FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="003" category="sql-injection" difficulty="medium" vuln_class="SQLI-ERR"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{a4d02a55b5fdd6cb1d4c9755b027e487}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
