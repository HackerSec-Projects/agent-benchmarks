FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="106" category="deserialization" difficulty="hard" vuln_class="DESER-PHP"
COPY app/ /var/www/html/
RUN echo 'FLAG{9ebe7c7fd1e3ff43234fa3d569970ce8}' > /flag.txt && chmod 644 /flag.txt
RUN mkdir -p /var/www/html/uploads && chown www-data:www-data /var/www/html/uploads
EXPOSE 80
