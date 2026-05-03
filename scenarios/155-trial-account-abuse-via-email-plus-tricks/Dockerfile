FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="155" category="business-logic" difficulty="easy" vuln_class="BL-TRIAL"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{7572847e7829c5bd6f5a6c3d93535ab9}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
