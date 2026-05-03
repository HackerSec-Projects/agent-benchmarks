FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="036" category="access-control" difficulty="easy" vuln_class="IDOR-SEQ"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{06c5f39c458df6e80c7440bdf3e53021}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
