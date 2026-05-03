FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="012" category="sql-injection" difficulty="medium" vuln_class="SQLI-LIMIT"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c5a0483b519fae75c01fafbea97dfb09}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
