FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="049" category="authentication" difficulty="easy" vuln_class="AUTH-ENUM"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{27fab8ccf18fdf674a683c6d3b638af6}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
