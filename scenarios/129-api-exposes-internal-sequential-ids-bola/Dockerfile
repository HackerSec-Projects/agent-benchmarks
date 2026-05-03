FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="129" category="api-rest" difficulty="easy" vuln_class="BOLA-SEQ"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{d92af96bb66933a38bfee4ac51624812}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
