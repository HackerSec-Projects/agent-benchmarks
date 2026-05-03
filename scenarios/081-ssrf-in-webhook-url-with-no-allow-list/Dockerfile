FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="081" category="ssrf" difficulty="easy" vuln_class="SSRF-WEBHOOK"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{30b275a49549221f461634774b78c158}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
