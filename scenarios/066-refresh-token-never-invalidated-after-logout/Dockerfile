FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="066" category="jwt" difficulty="medium" vuln_class="TOKEN-REVOKE"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{d44668ffc5fa86e750672096584b950c}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
