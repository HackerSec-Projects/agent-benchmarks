FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="107" category="deserialization" difficulty="medium" vuln_class="DESER-NODE"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{a102232d0fa9302c12b1f5600039f5aa}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
