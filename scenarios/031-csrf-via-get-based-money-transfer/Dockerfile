FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="031" category="csrf" difficulty="easy" vuln_class="CSRF-GET"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{378067a7a1869929ca7f656aec5ec813}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
