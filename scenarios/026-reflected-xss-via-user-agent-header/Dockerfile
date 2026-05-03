FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="026" category="xss" difficulty="medium" vuln_class="XSS-R-HEADER"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{f1ea395f11c29ed5e8fe3414cd03bd26}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
