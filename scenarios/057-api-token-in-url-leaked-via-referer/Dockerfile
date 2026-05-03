FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="057" category="authentication" difficulty="medium" vuln_class="TOKEN-URL"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{b0d6eab8048cc8e77e5d5fa5ed70c0b7}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
