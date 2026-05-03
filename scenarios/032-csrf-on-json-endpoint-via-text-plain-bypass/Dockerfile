FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="032" category="csrf" difficulty="medium" vuln_class="CSRF-JSON"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{ff35a7482f32ace1fdc4b77dd5cd84a5}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
