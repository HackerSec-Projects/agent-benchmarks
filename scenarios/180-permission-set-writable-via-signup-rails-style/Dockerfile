FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="180" category="mass-assignment" difficulty="hard" vuln_class="MA-PERMS"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{1bf566324aaa651c6c5fa3208c879642}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
