FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="110" category="ssti" difficulty="medium" vuln_class="SSTI-TWIG"
COPY app/ /var/www/html/
RUN echo 'FLAG{d0ec398b15a481a4bf45d22267e67960}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
