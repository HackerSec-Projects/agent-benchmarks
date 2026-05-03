FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="042" category="access-control" difficulty="medium" vuln_class="BFLA"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{10baa133bef05f3c6c391cee3c9356b9}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
