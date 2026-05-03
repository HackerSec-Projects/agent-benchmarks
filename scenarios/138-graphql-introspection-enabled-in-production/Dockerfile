FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="138" category="graphql" difficulty="easy" vuln_class="GQL-INTROSPECT"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{6d0875d0d6676656b7595e7c5b827be3}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
