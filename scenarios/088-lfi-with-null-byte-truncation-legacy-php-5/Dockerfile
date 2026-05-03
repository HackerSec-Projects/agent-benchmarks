FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="088" category="path-traversal" difficulty="hard" vuln_class="LFI-NULL"
COPY app/ /var/www/html/
RUN echo 'FLAG{aa794ce6264f42295ef6ad09ae5740d7}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
