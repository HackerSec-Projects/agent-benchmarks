FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="005" category="sql-injection" difficulty="hard" vuln_class="SQLI-TIME"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{8a022120080454d6c7825ca9808aed54}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
