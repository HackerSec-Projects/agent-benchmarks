FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="120" category="data-exposure" difficulty="medium" vuln_class="EXPOSE-GIT"
COPY app/ /var/www/html/
RUN echo 'FLAG{ed212093a206c85760ffe44a7a14526c}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
