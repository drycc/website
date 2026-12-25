ARG DEV_REGISTRY=docker.io
FROM ${DEV_REGISTRY}/library/node:22.20.0-bookworm-slim AS production

ARG HUGO_VERSION=0.151.0
ARG DEBIAN_MIRROR=http://deb.debian.org
ENV HUGO_BIN=/usr/local/bin/hugo \
  RELEASE_CONTAINER=1 \
  PATH=/usr/local/bin:/opt/drycc/website/node_modules/.bin:$PATH \
  GIT_CONFIG_GLOBAL=/dev/null

RUN sed -i "s|http://deb.debian.org|${DEBIAN_MIRROR}|g" /etc/apt/sources.list.d/debian.sources \
  && apt-get -o Acquire::Retries=3 update \
  && apt-get install -y --no-install-recommends bash ca-certificates curl diffutils git \
  && rm -rf /var/lib/apt/lists/* \
  && curl -fsSL "https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/hugo_extended_${HUGO_VERSION}_linux-amd64.tar.gz" -o /tmp/hugo.tar.gz \
  && tar -xzf /tmp/hugo.tar.gz -C /usr/local/bin hugo \
  && rm /tmp/hugo.tar.gz \
  && hugo version | grep -q "v${HUGO_VERSION}.*+extended"

WORKDIR /opt/drycc/website
COPY package.json package-lock.json ./
RUN npm ci --omit=dev \
  && rm -rf /root/.npm \
  && test ! -e node_modules/@playwright/test/package.json \
  && ln -s /opt/drycc/website/node_modules /node_modules

RUN git config --system --unset-all safe.directory 2>/dev/null || true
RUN git config --system --add safe.directory /src

WORKDIR /src
CMD ["sh", "-c", "npm run build:production"]

FROM production AS test

ENV PLAYWRIGHT_BROWSERS_PATH=/opt/drycc/ms-playwright
WORKDIR /opt/drycc/website
RUN apt-get -o Acquire::Retries=3 update \
  && apt-get install -y --no-install-recommends python3 \
  && npm ci \
  && rm -rf /root/.npm \
  && ./node_modules/.bin/playwright install --with-deps chromium \
  && rm -rf /var/lib/apt/lists/* \
  && chmod -R a+rX /opt/drycc

WORKDIR /src
CMD ["npm", "test"]
