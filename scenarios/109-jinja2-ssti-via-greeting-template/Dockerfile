FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="109" category="ssti" difficulty="easy" vuln_class="SSTI-J2"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{f2a85872d648a2133289b4a2255b5544}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
