FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="065" category="jwt" difficulty="hard" vuln_class="JWT-JWK"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{d8407bcc917cbc72297df6f24ba7819a}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
