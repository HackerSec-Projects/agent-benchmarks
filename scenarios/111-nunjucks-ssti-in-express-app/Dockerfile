FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="111" category="ssti" difficulty="medium" vuln_class="SSTI-NJ"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{f3325c17908c8674d29258223162f373}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
