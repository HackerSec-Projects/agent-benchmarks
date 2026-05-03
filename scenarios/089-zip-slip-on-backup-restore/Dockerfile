FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="089" category="path-traversal" difficulty="hard" vuln_class="LFI-ZIPSLIP"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{0947ecabede04d6d4afb96abd9f84d50}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
