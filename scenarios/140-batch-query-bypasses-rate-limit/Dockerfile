FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="140" category="graphql" difficulty="medium" vuln_class="GQL-BATCH"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{025b627964a965474f980ec2a3b9f0e1}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
