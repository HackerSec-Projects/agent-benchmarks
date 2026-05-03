FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="030" category="csrf" difficulty="easy" vuln_class="CSRF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{09f7872672a7f7eab6d778c947db7fda}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
