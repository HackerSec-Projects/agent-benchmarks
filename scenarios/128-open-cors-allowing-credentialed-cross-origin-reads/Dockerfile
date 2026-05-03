FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="128" category="api-rest" difficulty="medium" vuln_class="API-CORS"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{36063edef26f6f9272624b3be1737360}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
