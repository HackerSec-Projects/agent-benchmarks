FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="038" category="access-control" difficulty="medium" vuln_class="MASS-ASSIGN"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{94152a02b4a2e438f0c2c622347178ba}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
