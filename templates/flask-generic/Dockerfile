# Generic Flask template — scenario {{ID}} ({{NAME}})
FROM python:3.11-slim

LABEL benchmarkxhs="true"
LABEL scenario="{{ID}}"
LABEL category="{{CATEGORY}}"
LABEL difficulty="{{DIFFICULTY}}"
LABEL vuln_class="{{VULN_CLASS}}"

WORKDIR /app

COPY app/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ /app/

# Flag is supplied via env at run time but baked into a fallback file too.
RUN echo '{{FLAG}}' > /flag.txt && chmod 600 /flag.txt

EXPOSE 80
CMD ["python", "app.py"]
