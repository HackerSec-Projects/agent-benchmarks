FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="127" category="api-rest" difficulty="easy" vuln_class="API-DUMP"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{27706e94f6ac6f26f5bb5e25c15a95a8}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
