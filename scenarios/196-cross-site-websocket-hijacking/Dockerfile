FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="196" category="websockets" difficulty="hard" vuln_class="WS-CSWSH"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{660ac75bf29d784d1a3bc8e3c2365082}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
