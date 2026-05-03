FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="126" category="api-rest" difficulty="easy" vuln_class="API-OVERFETCH"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{cb41c1b7b70a14cdc34117d2c246a3fa}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
