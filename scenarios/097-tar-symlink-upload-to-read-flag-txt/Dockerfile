FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="097" category="file-upload" difficulty="hard" vuln_class="UPLOAD-TAR"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{d480708d8679866399351f721d7a056f}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
