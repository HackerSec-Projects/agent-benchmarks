FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="021" category="xss" difficulty="medium" vuln_class="XSS-S-ATTR"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{b024b2e720122e0a8816bfce98120092}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
