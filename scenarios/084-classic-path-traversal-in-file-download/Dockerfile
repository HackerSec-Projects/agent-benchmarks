FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="084" category="path-traversal" difficulty="easy" vuln_class="LFI"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN mkdir -p /var/www/files && \
    echo "Quarterly numbers (sample)" > /var/www/files/q1.txt && \
    echo "Marketing budget (sample)" > /var/www/files/marketing.txt && \
    echo 'FLAG{073aa0b879147a0ecc1b4a007316323b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
