# Scenario 013 uses a self-contained Express app with an in-memory mongo-like store
# to keep the container slim. Behaviour mirrors a real Mongo find() with operator injection.
FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="013" category="nosql-injection" difficulty="easy" vuln_class="NOSQLI-AUTH"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{8b186f39d45c25c6f01e1de1bf7b8da1}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
