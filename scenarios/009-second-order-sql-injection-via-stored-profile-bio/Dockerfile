FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="009" category="sql-injection" difficulty="hard" vuln_class="SQLI-SECOND"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{5d5bdbc484635609a1ce96c2cdbb4b3b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
