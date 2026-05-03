FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="098" category="file-upload" difficulty="medium" vuln_class="UPLOAD-SVG"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{3763ae0ca9ed2670288964d9e730efbd}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
