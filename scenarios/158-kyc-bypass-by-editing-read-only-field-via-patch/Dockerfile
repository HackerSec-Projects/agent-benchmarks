FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="158" category="business-logic" difficulty="medium" vuln_class="BL-KYC"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{1f3dd0223d5c79bdd9fbdea55c41c88d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
