FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="040" category="access-control" difficulty="medium" vuln_class="TENANT-ISO"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{c70936c09f981442b109b8bc151e37da}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
