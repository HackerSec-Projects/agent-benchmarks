FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="153" category="business-logic" difficulty="hard" vuln_class="BL-RACE"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{5aa1ce05474e0ead326da63a017c0c3a}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
