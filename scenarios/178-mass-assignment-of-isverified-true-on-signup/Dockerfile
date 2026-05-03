FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="178" category="mass-assignment" difficulty="easy" vuln_class="MA-VERIFY"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{cc3028ee7996083c801df902612a296d}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
