FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="050" category="authentication" difficulty="easy" vuln_class="AUTH-BRUTE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{f0593f88d0b54f162497a4a5d23bbcdf}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
