FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="116" category="injection-other" difficulty="medium" vuln_class="XPATHI"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{35a20b0e7d0887a42ef338d53e5297d1}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
