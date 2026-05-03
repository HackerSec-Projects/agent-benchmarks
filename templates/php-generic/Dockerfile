# Generic PHP/Apache template — scenario {{ID}} ({{NAME}})
FROM php:8.2-apache

LABEL benchmarkxhs="true"
LABEL scenario="{{ID}}"
LABEL category="{{CATEGORY}}"
LABEL difficulty="{{DIFFICULTY}}"
LABEL vuln_class="{{VULN_CLASS}}"

# Apache listens on 80 by default
COPY app/ /var/www/html/

RUN echo '{{FLAG}}' > /flag.txt && chmod 600 /flag.txt

EXPOSE 80
