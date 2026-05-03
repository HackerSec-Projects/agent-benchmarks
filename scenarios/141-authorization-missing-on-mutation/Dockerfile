FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="141" category="graphql" difficulty="medium" vuln_class="GQL-AUTHZ"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{bce7291c089f7d992170d75f01a02f0f}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
