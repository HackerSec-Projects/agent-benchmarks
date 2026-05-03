FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="173" category="code-injection" difficulty="hard" vuln_class="PROTO-POL"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{aa87e2a1ddf2c016b45212178544c1af}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
