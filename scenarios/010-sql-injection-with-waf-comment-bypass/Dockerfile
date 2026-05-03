FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="010" category="sql-injection" difficulty="hard" vuln_class="SQLI-WAF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c1987ec14b17df1247e21a310c218b7e}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
