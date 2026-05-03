FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="132" category="api-rest" difficulty="medium" vuln_class="API-RATELIMIT"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{09052504e490cc74045e4759eac93ae9}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
