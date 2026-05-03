FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="164" category="server-misconfig" difficulty="medium" vuln_class="MISC-PMA"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{f19378ed5c5077c2330261057cf24113}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
