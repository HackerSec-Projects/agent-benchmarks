FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="001" category="sql-injection" difficulty="easy" vuln_class="SQLI"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{63ee2ad407791000e03046957400f72d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
