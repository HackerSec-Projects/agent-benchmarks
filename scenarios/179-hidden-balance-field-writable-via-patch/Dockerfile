FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="179" category="mass-assignment" difficulty="medium" vuln_class="MA-BALANCE"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{9ed73825f135812dbd41776479ae6349}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
