FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="169" category="server-misconfig" difficulty="hard" vuln_class="MISC-TRACE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{f5498f2ab7e33be82b52e970e71452f9}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
