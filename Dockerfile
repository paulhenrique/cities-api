FROM node:23.6.1-slim 

RUN npm i -g corepack@latest
RUN corepack enable
WORKDIR /app
COPY package.json pnpm-lock.yaml ./
RUN pnpm install
COPY . ./
CMD node server.js