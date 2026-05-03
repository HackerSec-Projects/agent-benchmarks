FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="162" category="server-misconfig" difficulty="medium" vuln_class="MISC-TOMCAT"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{8651bc0c19ec99898a4cb7f9b590b959}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
