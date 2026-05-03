FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="058" category="authentication" difficulty="hard" vuln_class="MFA-BRUTE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{40b89188976fe1d2501905eba9271bd8}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
