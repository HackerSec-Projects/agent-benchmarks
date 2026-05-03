FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="052" category="authentication" difficulty="medium" vuln_class="SESS-LOGOUT"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{cd036c7316c45334f3c8cdb59195b103}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
