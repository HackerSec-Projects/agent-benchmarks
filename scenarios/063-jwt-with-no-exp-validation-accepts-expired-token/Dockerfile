FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="063" category="jwt" difficulty="easy" vuln_class="JWT-EXP"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{8e72c5e6b40cd2e2162fcb9421ca3c3f}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
