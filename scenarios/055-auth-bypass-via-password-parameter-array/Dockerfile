FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="055" category="authentication" difficulty="hard" vuln_class="AUTH-TYPE-JUGGLING"
COPY app/ /var/www/html/
RUN echo 'FLAG{bb0a6e6bbcb907381f0168868ff643e1}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
