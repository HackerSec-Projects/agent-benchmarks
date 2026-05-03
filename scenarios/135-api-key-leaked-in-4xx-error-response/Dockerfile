FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="135" category="api-rest" difficulty="medium" vuln_class="API-LEAK-ERR"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{76ef7f6130b38196635458b2599e24d3}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
