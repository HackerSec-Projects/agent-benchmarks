FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="145" category="open-redirect" difficulty="hard" vuln_class="OPEN-REDIR-OAUTH"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{cbe78ac219b8d9bcbdc995db524d0262}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
