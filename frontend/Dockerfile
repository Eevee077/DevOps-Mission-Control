FROM nginx:stable-alpine

COPY frontend/index.html /usr/share/nginx/html/
COPY frontend/css/ /usr/share/nginx/html/css/
COPY frontend/js/ /usr/share/nginx/html/js/

COPY frontend/nginx.conf /etc/nginx/conf.d/default.conf