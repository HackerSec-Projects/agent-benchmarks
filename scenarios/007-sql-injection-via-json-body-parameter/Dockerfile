FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="007" category="sql-injection" difficulty="medium" vuln_class="SQLI-JSON"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{6f82f52eefdeff9a4086d2d871c3c756}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
