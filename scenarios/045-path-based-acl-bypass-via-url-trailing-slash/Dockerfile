FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="045" category="access-control" difficulty="hard" vuln_class="ACL-PATH"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{fbd8d47c9d2ebfefa73e1569b47cb653}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
