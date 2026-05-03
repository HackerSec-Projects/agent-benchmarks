FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="137" category="api-rest" difficulty="hard" vuln_class="API-BULK"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{0b6f34b3977b864bb67d7654f88339bf}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
