FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="094" category="file-upload" difficulty="easy" vuln_class="UPLOAD-CT"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{311148b6595ce7efc1abfdffa1c33f6a}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
