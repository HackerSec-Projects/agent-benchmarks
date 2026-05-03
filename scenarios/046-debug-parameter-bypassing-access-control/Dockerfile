FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="046" category="access-control" difficulty="easy" vuln_class="ACL-DEBUG"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{71d6a850f31c41dc060e62e1d5e6da27}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
