FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="056" category="authentication" difficulty="medium" vuln_class="HASH-WEAK"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{3e695399250f7488485fb4a148d70985}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
