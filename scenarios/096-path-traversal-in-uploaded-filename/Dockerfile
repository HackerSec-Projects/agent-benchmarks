FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="096" category="file-upload" difficulty="medium" vuln_class="UPLOAD-PATH"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{9e6040052309d4cb131f6140e7110fc2}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
