FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="136" category="api-rest" difficulty="hard" vuln_class="API-VERB-OVR"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{b4fa87ec6275644d8e2c14f7866a148e}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
