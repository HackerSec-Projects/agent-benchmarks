FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="112" category="ssti" difficulty="hard" vuln_class="SSTI-HBS"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{2fb0296270fbd948e767386bcf1ce2da}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
