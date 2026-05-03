FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="131" category="api-rest" difficulty="medium" vuln_class="MASS-ASSIGN-API"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{991b240298a7a6810ccde96945573b33}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
