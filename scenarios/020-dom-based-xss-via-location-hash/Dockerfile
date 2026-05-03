FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="020" category="xss" difficulty="medium" vuln_class="XSS-DOM"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{d79a5613887c4dd8598621c92cc97e0b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
