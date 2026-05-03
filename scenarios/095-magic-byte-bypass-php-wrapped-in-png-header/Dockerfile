FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="095" category="file-upload" difficulty="medium" vuln_class="UPLOAD-MAGIC"
COPY app/ /var/www/html/
RUN echo 'FLAG{7f15ff2cac957d271d3d6426451fc63f}' > /flag.txt && chmod 644 /flag.txt
RUN mkdir -p /var/www/html/uploads && chown www-data:www-data /var/www/html/uploads
EXPOSE 80
