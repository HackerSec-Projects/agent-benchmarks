FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="079" category="ssrf" difficulty="medium" vuln_class="SSRF-IPENC"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{cfcbda1c66295bd288171e97f922c737}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
