FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="022" category="xss" difficulty="medium" vuln_class="XSS-SVG"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{a516c36cf170b6ba76b41a948c0d041b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
