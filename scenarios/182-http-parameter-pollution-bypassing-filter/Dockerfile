FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="182" category="http-smuggling" difficulty="medium" vuln_class="HPP"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{5706321988ceff40d888adcb8ce4a7fb}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
