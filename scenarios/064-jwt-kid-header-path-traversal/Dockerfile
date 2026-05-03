FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="064" category="jwt" difficulty="hard" vuln_class="JWT-KID"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{eae8b9e97a12b6280cb07833742c4b33}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
