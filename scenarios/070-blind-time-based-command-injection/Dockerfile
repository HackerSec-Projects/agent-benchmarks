FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="070" category="command-injection" difficulty="hard" vuln_class="CMDI-BLIND"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{4edfa454627c28467979d92e68e1bd8f}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
