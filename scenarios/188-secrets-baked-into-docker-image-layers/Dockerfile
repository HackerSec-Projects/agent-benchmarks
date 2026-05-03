FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="188" category="cloud-container" difficulty="medium" vuln_class="CLOUD-IMG"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{86968f9070b826fa97fba88d37f609dc}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
