FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="157" category="business-logic" difficulty="hard" vuln_class="BL-REFUND"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{48b3f997341174763e0e72f2dcd80e87}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
