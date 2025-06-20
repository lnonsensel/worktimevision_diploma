FROM node:18-alpine as builder

WORKDIR /app

COPY package.json package-lock.json ./
RUN npm ci --silent

COPY public ./public
COPY src ./src
RUN sed -i 's/%PUBLIC_URL%\///g' public/index.html

RUN npm run build

FROM nginx:1.23-alpine

RUN rm -rf /etc/nginx/conf.d/default.conf

COPY nginx.conf /etc/nginx/conf.d/

COPY --from=builder /app/build /usr/share/nginx/html
COPY --from=builder /app/public/favicon.ico /usr/share/nginx/html/favicon.ico

RUN chown -R nginx:nginx /usr/share/nginx/html && \
    chmod -R 755 /usr/share/nginx/html && \
    chmod 644 /usr/share/nginx/html/favicon.ico

RUN ls -la /usr/share/nginx/html/favicon.ico

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]