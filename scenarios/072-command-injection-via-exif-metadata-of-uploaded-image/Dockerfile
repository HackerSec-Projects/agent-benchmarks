FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="072" category="command-injection" difficulty="hard" vuln_class="CMDI-EXIF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{4d447ebe9babfa386856ada5f0e63994}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
