FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="041" category="access-control" difficulty="easy" vuln_class="BOLA"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{8761ebb8891f84869f8a7a6dd79f36cd}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
