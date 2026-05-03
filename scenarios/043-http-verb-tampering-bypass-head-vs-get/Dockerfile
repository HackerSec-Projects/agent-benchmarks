FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="043" category="access-control" difficulty="hard" vuln_class="VERB-TAMPER"
COPY app/ /var/www/html/
RUN echo 'FLAG{4a9f9dfcf0df1109aa875f5215e20372}' > /flag.txt && chmod 644 /flag.txt
RUN htpasswd -bc /etc/apache2/.htpasswd admin "$(head -c16 /dev/urandom|base64)" 2>/dev/null || true
EXPOSE 80
