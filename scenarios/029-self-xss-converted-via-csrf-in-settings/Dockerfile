FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="029" category="xss" difficulty="hard" vuln_class="XSS-SELF+CSRF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{9e783d7ad23d75ae2e971462e828d48e}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
