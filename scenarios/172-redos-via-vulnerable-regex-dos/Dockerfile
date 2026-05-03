FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="172" category="code-injection" difficulty="hard" vuln_class="REDOS"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{7398c37746cbcf035aca521445901d39}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
