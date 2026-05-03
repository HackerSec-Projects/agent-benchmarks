FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="087" category="path-traversal" difficulty="hard" vuln_class="LFI-LOG"
COPY app/ /var/www/html/
RUN echo 'FLAG{1ece7bb9288e3c53b15d4f8e847ad749}' > /flag.txt && chmod 644 /flag.txt
RUN mkdir -p /var/log/poison && chmod 777 /var/log/poison
EXPOSE 80
