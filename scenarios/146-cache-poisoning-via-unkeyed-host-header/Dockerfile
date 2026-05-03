FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="146" category="misconfiguration" difficulty="hard" vuln_class="CACHE-POISON"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{b5b6b5ea2e395b68760dd3ebade17891}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
