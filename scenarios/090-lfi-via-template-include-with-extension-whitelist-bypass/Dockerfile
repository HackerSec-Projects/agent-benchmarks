FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="090" category="path-traversal" difficulty="medium" vuln_class="LFI-EXT"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{8146ef4a02385225248b8ebab019e232}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
