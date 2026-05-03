FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="086" category="path-traversal" difficulty="medium" vuln_class="LFI-WRAPPER"
COPY app/ /var/www/html/
RUN echo 'FLAG{8c7d3cb2891c33ae577834ac01eec46f}' > /flag.txt && chmod 644 /flag.txt && \
    sed -i 's/^allow_url_include = .*/allow_url_include = Off/; s/^allow_url_fopen = .*/allow_url_fopen = On/' /usr/local/etc/php/php.ini-development 2>/dev/null || true
EXPOSE 80
