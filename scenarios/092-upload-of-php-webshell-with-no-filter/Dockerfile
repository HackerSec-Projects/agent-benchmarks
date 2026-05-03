FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="092" category="file-upload" difficulty="easy" vuln_class="UPLOAD-RCE"
RUN mkdir -p /var/www/html/uploads && chown www-data:www-data /var/www/html/uploads
COPY app/ /var/www/html/
RUN echo 'FLAG{2bfd05129a494b2112015f69120c466a}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
