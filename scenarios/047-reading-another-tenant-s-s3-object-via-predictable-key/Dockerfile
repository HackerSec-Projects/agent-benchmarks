FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="047" category="access-control" difficulty="hard" vuln_class="STORAGE-IDOR"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c844e5d4b9421c715d1138080cb0d641}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
