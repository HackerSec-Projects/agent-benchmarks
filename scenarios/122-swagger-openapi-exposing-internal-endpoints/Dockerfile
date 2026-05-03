FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="122" category="data-exposure" difficulty="medium" vuln_class="EXPOSE-SWAGGER"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{18ebfed50e8a6745f15df6facd5b63ae}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
