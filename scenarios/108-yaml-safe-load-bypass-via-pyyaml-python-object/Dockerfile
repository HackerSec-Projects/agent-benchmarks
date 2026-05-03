FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="108" category="deserialization" difficulty="medium" vuln_class="DESER-YAML"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{1d9ed355718a2f48fa0a79660df84a98}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
