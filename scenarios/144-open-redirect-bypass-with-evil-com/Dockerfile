FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="144" category="open-redirect" difficulty="medium" vuln_class="OPEN-REDIR-BYP"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{126ae1fc72d130bf59bac8f4d7b10b91}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
