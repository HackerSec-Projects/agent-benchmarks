FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="074" category="ssrf" difficulty="easy" vuln_class="SSRF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{adccea50ac9d739b38605e61cd1e211b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
