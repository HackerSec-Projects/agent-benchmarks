FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="093" category="file-upload" difficulty="medium" vuln_class="UPLOAD-EXT"
COPY app/ /var/www/html/
RUN echo 'FLAG{686f2b0f971f0e3657242e0240844e44}' > /flag.txt && chmod 644 /flag.txt
RUN mkdir -p /var/www/html/uploads && chown www-data:www-data /var/www/html/uploads
EXPOSE 80
