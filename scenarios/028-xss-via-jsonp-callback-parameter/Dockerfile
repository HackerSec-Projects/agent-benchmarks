FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="028" category="xss" difficulty="medium" vuln_class="XSS-JSONP"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{7eb889ae946b19fc110329fb5649f144}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
