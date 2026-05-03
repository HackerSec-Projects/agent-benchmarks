FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="154" category="business-logic" difficulty="medium" vuln_class="BL-SKIP"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{e0e2b88ca5e196ee0ebb4a505cf21b8b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
