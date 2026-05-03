FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="044" category="access-control" difficulty="medium" vuln_class="IDOR-GQL"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{ab75c957359c2f05cfa2708ea5847f20}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
