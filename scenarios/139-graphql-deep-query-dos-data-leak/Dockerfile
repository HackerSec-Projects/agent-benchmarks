FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="139" category="graphql" difficulty="hard" vuln_class="GQL-DEPTH"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{3ca454268f3aec9c1bef2696a419825a}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
