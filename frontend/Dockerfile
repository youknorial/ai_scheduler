FROM node:22-slim

WORKDIR /app

RUN corepack enable

COPY .npmrc package.json pnpm-lock.yaml* pnpm-workspace.yaml ./
RUN pnpm install

COPY . .
