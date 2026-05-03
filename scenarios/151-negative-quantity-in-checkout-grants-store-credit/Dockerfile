FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="151" category="business-logic" difficulty="easy" vuln_class="BL-NEG"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{603657cb7bc868433a25e5d9f40fa136}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
