FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="156" category="business-logic" difficulty="easy" vuln_class="BL-SHIP"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{2d51f8e7aee7150fe1870baa22de6cd9}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
