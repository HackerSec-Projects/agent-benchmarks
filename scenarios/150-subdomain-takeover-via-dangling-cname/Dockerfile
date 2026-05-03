FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="150" category="misconfiguration" difficulty="hard" vuln_class="SUB-TAKEOVER"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c21b2b04aead9929e9b2737b4b092197}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
