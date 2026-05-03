FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="054" category="authentication" difficulty="medium" vuln_class="AUTH-RESET-REUSE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{b29005419d63f248f5f46ebc9b537890}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
