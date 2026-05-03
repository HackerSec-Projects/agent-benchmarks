FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="015" category="nosql-injection" difficulty="medium" vuln_class="NOSQLI-REGEX"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{43aa25ed7afe906867ce80241e33ff05}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
