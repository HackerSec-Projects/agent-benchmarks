FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="102" category="xxe" difficulty="hard" vuln_class="XXE-DOCX"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{238ac1bbeee5332334c2be85c1fd9d91}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
