FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="060" category="jwt" difficulty="easy" vuln_class="JWT-NONE"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{fc9409fac7dd5190e5c4ac11f90433dd}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
