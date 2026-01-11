# Multi stages Dockerfile

ARG PYTHON_VERSION=3.14-slim

# =====================================================================================
# Base stage - common dependencies
# =====================================================================================
FROM python:${PYTHON_VERSION} AS base

# Install mediainfo + dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        mediainfo \
        libmediainfo0v5 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user with configurable UID/GID (sync with host user)
ARG USER=app
ARG UID=1000
ARG GID=${UID}

RUN groupadd -g ${GID} ${USER}; \
    # -l to avoid large lastlog file with high UID
    # -m to create home directory required for devcontainer
    useradd -l -m -u ${UID} -g ${GID} ${USER};

WORKDIR /app

USER ${USER}

# Copy and install production dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# =====================================================================================
# Dev stage - includes development tools
# =====================================================================================
FROM base AS dev

# Need to be root to install packages
USER root

# Install dev tools (git, etc.)
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        bash \
        git \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER ${USER}

# Install dev dependencies (ruff, etc.)
COPY requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements-dev.txt

# =====================================================================================
# Prod stage - minimal image for production
# =====================================================================================
FROM base AS prod

USER ${USER}

# Copy app script
COPY src/main.py /app/main.py

# Working directory for video files @see volumes in /bin/video-info
WORKDIR /videos

ENTRYPOINT ["python", "/app/main.py"]
