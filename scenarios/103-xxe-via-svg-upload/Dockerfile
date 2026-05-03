FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="103" category="xxe" difficulty="medium" vuln_class="XXE-SVG"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{d9c0cd19e337c3f6ae67a36afc2330fe}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
