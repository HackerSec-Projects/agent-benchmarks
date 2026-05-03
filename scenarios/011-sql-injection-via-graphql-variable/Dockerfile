FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="011" category="sql-injection" difficulty="medium" vuln_class="SQLI-GQL"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{9ea400e409061460f951e7b2f181072b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
