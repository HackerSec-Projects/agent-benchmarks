FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="125" category="data-exposure" difficulty="medium" vuln_class="EXPOSE-TRACE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{d243c30a8c883f851f5241cbe2451c9b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
