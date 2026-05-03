FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="017" category="nosql-injection" difficulty="hard" vuln_class="NOSQLI-ES"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{c200d216cc61e91057d8eb6447da86f0}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
