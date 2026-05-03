FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="091" category="path-traversal" difficulty="hard" vuln_class="RFI"
COPY app/ /var/www/html/
RUN echo 'FLAG{df68056667e358c052d5e1c87a8bdbe1}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
