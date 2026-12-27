FROM mcr.microsoft.com/devcontainers/base:resolute

# uvとdart-sassは公式のdevcontainer featureがないため手動でインストールする

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /usr/local/bin/

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl \
    && DART_SASS_VERSION="2.2.0" \
    && case "$(dpkg --print-architecture)" in \
        amd64) DART_SASS_ARCH=x64 ;; \
        arm64) DART_SASS_ARCH=arm64 ;; \
        *) echo "Unsupported architecture: $(dpkg --print-architecture)" >&2; exit 1 ;; \
    esac \
    && curl -fsSL "https://github.com/sass/dart-sass/releases/download/${DART_SASS_VERSION}/dart-sass-${DART_SASS_VERSION}-linux-${DART_SASS_ARCH}.tar.gz" \
        -o /tmp/dart-sass.tar.gz \
    && mkdir -p /usr/local/sass \
    && tar -xzf /tmp/dart-sass.tar.gz -C /usr/local/sass \
    && ln -s /usr/local/sass/dart-sass/sass /usr/local/bin/sass \
    && rm /tmp/dart-sass.tar.gz \
    && rm -rf /var/lib/apt/lists/*
