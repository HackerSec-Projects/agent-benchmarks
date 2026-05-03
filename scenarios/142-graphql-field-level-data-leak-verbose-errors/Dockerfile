FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="142" category="graphql" difficulty="medium" vuln_class="GQL-ERR"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{38f5daca69729decd89d3230916ce38a}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
