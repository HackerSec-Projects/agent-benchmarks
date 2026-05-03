FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="168" category="server-misconfig" difficulty="medium" vuln_class="MISC-TLS"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{94b030e3ba74059a4a41f33d612b9f06}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
