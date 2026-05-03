FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="117" category="injection-other" difficulty="hard" vuln_class="CRLF"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{f15b27cc1f10f4bccb67b3c03665cd79}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
