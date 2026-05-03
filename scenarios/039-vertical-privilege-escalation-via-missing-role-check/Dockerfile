FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="039" category="access-control" difficulty="easy" vuln_class="PRIV-ESC"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{3c795926d39e804d1d7e4c2787e72107}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
