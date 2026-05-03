FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="059" category="authentication" difficulty="hard" vuln_class="OAUTH-OPEN"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c8da66961eaf5bd1fb5148f0e23e2c71}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
