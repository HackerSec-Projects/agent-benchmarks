FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="037" category="access-control" difficulty="medium" vuln_class="IDOR-UUID"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{285c2629ab8afd0798c0f73faddab1c9}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
