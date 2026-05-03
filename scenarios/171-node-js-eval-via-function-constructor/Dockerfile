FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="171" category="code-injection" difficulty="medium" vuln_class="EVAL-NODE"
WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo 'FLAG{0b29142b71f202dda7fab72ecd613245}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
