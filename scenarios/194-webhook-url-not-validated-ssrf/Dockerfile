FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="194" category="webhooks" difficulty="medium" vuln_class="WH-SSRF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{875fa2fbe41bf1c75c6bc98fd4106cae}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
