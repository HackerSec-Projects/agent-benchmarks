FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="016" category="nosql-injection" difficulty="hard" vuln_class="NOSQLI-OP"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{80c77a20bbfca592cd982ff3f1a4634b}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
