FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="114" category="ssti" difficulty="hard" vuln_class="SSTI-EMAIL"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{6a2f56a77618f9e279052d2b951af86a}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
