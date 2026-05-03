FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="124" category="data-exposure" difficulty="easy" vuln_class="EXPOSE-PHPINFO"
COPY app/ /var/www/html/
RUN echo 'FLAG{1c77fff82496e524a4a4d3c9dc26fece}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
