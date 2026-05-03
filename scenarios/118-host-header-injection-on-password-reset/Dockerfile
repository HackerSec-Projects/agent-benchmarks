FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="118" category="injection-other" difficulty="medium" vuln_class="HOST-HEADER"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{c1d8bccc08a1d114551911e18bc63901}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
