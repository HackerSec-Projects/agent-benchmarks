FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="160" category="business-logic" difficulty="hard" vuln_class="BL-FX"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{03e7c2678f651ef5dd56db07b9b7fb1a}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
