FROM nginx:alpine
COPY index.html data.json .nojekyll /usr/share/nginx/html/
EXPOSE 80
