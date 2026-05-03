FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="082" category="ssrf" difficulty="medium" vuln_class="SSRF-302"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{81bc7b6c75a08b7c9e00fcb4570f7bbf}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
