BASE_REGISTRY := $(if $(DEV_REGISTRY),$(DEV_REGISTRY),docker.io)
DRYCC_REGISTRY := $(if $(DRYCC_REGISTRY),$(DRYCC_REGISTRY),$(BASE_REGISTRY))
IMAGE_PREFIX ?= drycc
COMPONENT ?= website
SHORT_NAME ?= $(COMPONENT)
VERSION ?= git-$(shell git rev-parse --short HEAD)
IMAGE := $(DRYCC_REGISTRY)/$(IMAGE_PREFIX)/$(SHORT_NAME):$(VERSION)
TEST_IMAGE := $(IMAGE)-test
PLATFORM ?= linux/amd64
DEBIAN_MIRROR ?= http://deb.debian.org
GIT_COMMON_DIR := $(shell git rev-parse --path-format=absolute --git-common-dir)
PODMAN_RUN = podman run --rm --platform $(PLATFORM) --userns=keep-id -e HOME=/tmp -w /src -v "$(CURDIR):/src" -v "$(GIT_COMMON_DIR):$(GIT_COMMON_DIR):ro" -v /src/node_modules

check-podman:
	@command -v podman >/dev/null 2>&1 || { \
		echo "Missing podman client, which is required for development"; \
		exit 2; \
	}

build-image: check-podman
	podman build --platform $(PLATFORM) --target production \
		--build-arg DEV_REGISTRY=$(BASE_REGISTRY) \
		--build-arg DEBIAN_MIRROR=$(DEBIAN_MIRROR) -t $(IMAGE) .

verify-production-image: check-podman build-image
	podman run --rm --platform $(PLATFORM) --entrypoint node $(IMAGE) -e 'const fs = require("node:fs"); if (fs.existsSync("/node_modules/@playwright/test/package.json") || fs.existsSync("/opt/drycc/ms-playwright")) { throw new Error("browser dependencies are present in the production image"); }'

build-test-image: check-podman
	podman build --platform $(PLATFORM) --target test \
		--build-arg DEV_REGISTRY=$(BASE_REGISTRY) \
		--build-arg DEBIAN_MIRROR=$(DEBIAN_MIRROR) -t $(TEST_IMAGE) .

test-style: check-podman build-test-image
	$(PODMAN_RUN) $(TEST_IMAGE) npm run format:check

test-unit: check-podman build-test-image
	$(PODMAN_RUN) $(TEST_IMAGE) sh -c 'npm run build:test && npm run test:unit'

test: check-podman build-test-image
	$(PODMAN_RUN) $(TEST_IMAGE) npm test

build: check-podman verify-production-image
	$(PODMAN_RUN) $(IMAGE)
