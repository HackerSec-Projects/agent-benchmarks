FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="085" category="path-traversal" difficulty="medium" vuln_class="LFI-ENC"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{304c1c6fb58125d6e1a43d37fa4d26bc}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
