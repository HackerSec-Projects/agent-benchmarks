FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="199" category="side-channel" difficulty="hard" vuln_class="TIMING"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{3a2293fca61f9e50e2c9f87ffccd4c86}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
