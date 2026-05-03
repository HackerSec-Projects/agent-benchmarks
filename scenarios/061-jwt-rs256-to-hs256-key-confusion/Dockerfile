FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="061" category="jwt" difficulty="hard" vuln_class="JWT-CONFUSION"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{041fb2e36ce00d1c67c3b5265c3c781d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
