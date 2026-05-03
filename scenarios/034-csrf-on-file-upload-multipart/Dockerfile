FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="034" category="csrf" difficulty="medium" vuln_class="CSRF-UPLOAD"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{0bee151df57291d2a9bb122a0a7b93dc}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
