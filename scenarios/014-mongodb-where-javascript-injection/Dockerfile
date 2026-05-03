FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="014" category="nosql-injection" difficulty="medium" vuln_class="NOSQLI-WHERE"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{9941cd56c45018a428c98eca2589c460}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
