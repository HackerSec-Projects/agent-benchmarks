FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="104" category="xxe" difficulty="hard" vuln_class="XXE-SSRF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{d1d9462c3046171d8f6700948845cd6d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
