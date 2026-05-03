FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="062" category="jwt" difficulty="medium" vuln_class="JWT-WEAK"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{cd3b73f98f18641b785aec55b0b71212}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
