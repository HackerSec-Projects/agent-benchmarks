FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="033" category="csrf" difficulty="medium" vuln_class="CSRF-TOKEN"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{ddadd0bedbe8bcc23e3264e0be42de79}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
