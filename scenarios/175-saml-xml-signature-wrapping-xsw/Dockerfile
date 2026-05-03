FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="175" category="oauth-sso" difficulty="hard" vuln_class="SAML-XSW"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c7c064c58bfd4d41d8e364365a5cdede}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
