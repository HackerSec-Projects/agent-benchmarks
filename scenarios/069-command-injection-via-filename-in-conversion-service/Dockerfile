FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="069" category="command-injection" difficulty="medium" vuln_class="CMDI-FILE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{075ce44994c73924d434e5ed7491daed}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
