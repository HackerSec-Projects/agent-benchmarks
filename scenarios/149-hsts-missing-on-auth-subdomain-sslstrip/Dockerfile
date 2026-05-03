FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="149" category="misconfiguration" difficulty="medium" vuln_class="HSTS"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{2273ab3f1ad4d5cc9b90cbd53fc779ea}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
