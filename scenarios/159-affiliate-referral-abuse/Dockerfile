FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="159" category="business-logic" difficulty="medium" vuln_class="BL-REFERRAL"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo 'FLAG{de410d8bdbd27845279a05f719ab65d4}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["python", "app.py"]
