FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="176" category="oauth-sso" difficulty="hard" vuln_class="OIDC-NONCE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c94efe83f122d36aac914ea17aaf3560}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
