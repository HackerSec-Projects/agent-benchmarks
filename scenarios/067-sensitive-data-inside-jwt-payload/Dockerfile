FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="067" category="jwt" difficulty="easy" vuln_class="JWT-LEAK"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{264d0a8c140c6679001a0c2cb9f4b5f4}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
