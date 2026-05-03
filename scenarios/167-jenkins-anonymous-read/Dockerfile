FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="167" category="server-misconfig" difficulty="medium" vuln_class="MISC-JENKINS"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{59139f2120ca6179fec1353bfaf0c5a8}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
