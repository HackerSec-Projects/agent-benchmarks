FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="198" category="microservices" difficulty="hard" vuln_class="MS-INTERNAL"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{672bfce6bd0835bb6a36a9210346700c}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
