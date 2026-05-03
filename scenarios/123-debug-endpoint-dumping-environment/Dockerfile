FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="123" category="data-exposure" difficulty="easy" vuln_class="EXPOSE-DEBUG"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{725eaaa71650165aeac4a8dcc28db2ce}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
