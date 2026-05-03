FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="163" category="server-misconfig" difficulty="medium" vuln_class="MISC-ACTUATOR"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{7967d2f63b92a7daada639f74920e71c}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
