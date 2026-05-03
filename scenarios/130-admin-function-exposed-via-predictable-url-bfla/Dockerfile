FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="130" category="api-rest" difficulty="medium" vuln_class="BFLA-URL"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{b1ba3206ed6a9a9b5370b602d384cb1b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
