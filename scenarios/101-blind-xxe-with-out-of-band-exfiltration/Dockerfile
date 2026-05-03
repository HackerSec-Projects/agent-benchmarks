FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="101" category="xxe" difficulty="hard" vuln_class="XXE-OOB"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{8626738cb66d698e4d2f37e55999de5c}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
