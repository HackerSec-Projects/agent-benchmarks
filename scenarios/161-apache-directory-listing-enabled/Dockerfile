FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="161" category="server-misconfig" difficulty="easy" vuln_class="MISC-DIRLIST"
COPY app/ /var/www/html/
RUN echo 'FLAG{2e72553ef11dd88f789acf1c2289ada8}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
