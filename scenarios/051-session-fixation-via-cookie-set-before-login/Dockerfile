FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="051" category="authentication" difficulty="medium" vuln_class="SESS-FIX"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{a06fa8a88705e23edfa65cb90e7e8f9b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
