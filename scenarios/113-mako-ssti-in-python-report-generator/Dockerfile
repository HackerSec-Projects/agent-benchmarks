FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="113" category="ssti" difficulty="medium" vuln_class="SSTI-MAKO"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{05237803d685cb26bd6518f2fb194a12}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
