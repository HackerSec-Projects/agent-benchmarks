FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="143" category="open-redirect" difficulty="easy" vuln_class="OPEN-REDIR"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{bebd471a82ae14ccb0f221db66bb0122}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
