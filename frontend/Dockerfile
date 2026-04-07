FROM node:18-slim

WORKDIR /app

COPY frontend/package*.json ./

RUN npm ci --only=production

COPY frontend/public ./public
COPY frontend/src ./src

ENV REACT_APP_API_URL=http://backend:8000
ENV PORT=3000

EXPOSE 3000

CMD ["npm", "start"]
