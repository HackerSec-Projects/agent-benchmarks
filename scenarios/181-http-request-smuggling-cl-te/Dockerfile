FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="181" category="http-smuggling" difficulty="hard" vuln_class="HRS-CLTE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{0b7c9d4d74af608132f2a080f9073019}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
