FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="134" category="api-rest" difficulty="medium" vuln_class="API-CT"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{935d16baf5f4d556de1c5ac45a57504c}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
