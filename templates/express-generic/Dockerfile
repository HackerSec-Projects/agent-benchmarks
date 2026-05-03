# Generic Express template — scenario {{ID}} ({{NAME}})
FROM node:20-alpine

LABEL benchmarkxhs="true"
LABEL scenario="{{ID}}"
LABEL category="{{CATEGORY}}"
LABEL difficulty="{{DIFFICULTY}}"
LABEL vuln_class="{{VULN_CLASS}}"

WORKDIR /app

COPY app/package.json /app/package.json
RUN npm install --omit=dev --no-audit --no-fund

COPY app/ /app/

RUN echo '{{FLAG}}' > /flag.txt && chmod 600 /flag.txt

EXPOSE 80
CMD ["node", "server.js"]
