FROM redis:7-alpine
LABEL benchmarkxhs="true" scenario="165" category="server-misconfig" difficulty="easy" vuln_class="MISC-REDIS"
RUN echo 'FLAG{62474544522394f0f2eae87364f98745}' > /flag.txt && chmod 644 /flag.txt
# Redis listens on 6379 inside the container. We map host:8165 -> 6379 by
# adjusting the EXPOSE line in the orchestrator. To keep the orchestrator
# uniform on container port 80, run a tiny socat to relay 80 -> 6379.
RUN apk add --no-cache socat
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh && echo "FLAG_KEY:" && echo
EXPOSE 80
ENTRYPOINT ["/entrypoint.sh"]
