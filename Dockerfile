FROM node:22-alpine
WORKDIR /app
COPY packages/partspec-mcp-npm/bin/partspec-mcp.mjs /app/partspec-mcp.mjs
ENTRYPOINT ["node", "/app/partspec-mcp.mjs"]
