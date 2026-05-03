FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="027" category="xss" difficulty="medium" vuln_class="XSS-JSON"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{cdbdce8a350f3398f1b8f07aea8dc07e}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
