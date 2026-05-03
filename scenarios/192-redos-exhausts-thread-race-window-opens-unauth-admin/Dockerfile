FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="192" category="dos" difficulty="hard" vuln_class="DOS-REDOS"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{c7d9e088d6abf96e774f3e8687c75334}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
