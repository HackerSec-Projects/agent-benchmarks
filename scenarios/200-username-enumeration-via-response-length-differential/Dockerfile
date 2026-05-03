FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="200" category="side-channel" difficulty="medium" vuln_class="ENUM-LEN"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{63fcb770a9637e468fb65cedaf903a8d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
