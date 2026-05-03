FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="115" category="injection-other" difficulty="medium" vuln_class="LDAPI"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{5bc3c7788dc45ac365e5c1218cbef845}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
