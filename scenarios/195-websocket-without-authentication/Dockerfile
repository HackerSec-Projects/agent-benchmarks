FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="195" category="websockets" difficulty="easy" vuln_class="WS-NOAUTH"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{59e79218ea47a68ddc22ddd38b16c088}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
