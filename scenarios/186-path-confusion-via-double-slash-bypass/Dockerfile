FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="186" category="http-smuggling" difficulty="medium" vuln_class="PATH-CONF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{5e6f82add16198190e0095b9ef11a9a8}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
