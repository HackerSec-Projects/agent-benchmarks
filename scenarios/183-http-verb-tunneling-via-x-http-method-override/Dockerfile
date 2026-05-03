FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="183" category="http-smuggling" difficulty="medium" vuln_class="HVO"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{edb387e2fef6539c303285ae736bf1a4}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
