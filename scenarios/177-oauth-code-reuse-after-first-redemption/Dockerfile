FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="177" category="oauth-sso" difficulty="medium" vuln_class="OAUTH-CODE-REUSE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{32c178af4ae35c0f87fe409bcdc05859}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
