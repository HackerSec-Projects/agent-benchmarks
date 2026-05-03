FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="193" category="webhooks" difficulty="easy" vuln_class="WH-NOSIG"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{1fea16f83bd5f96e1e0d494807b49c60}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
