FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="121" category="data-exposure" difficulty="easy" vuln_class="EXPOSE-BACKUP"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{370cbe492c5b3db8aa49a1563119597d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
