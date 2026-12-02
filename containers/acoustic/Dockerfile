# CPU-first acoustic modelling environment.
# The published image digest is the immutable record of the resolved environment.
FROM python:3.12-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MPLBACKEND=Agg

RUN apt-get update \
    && apt-get install --no-install-recommends -y \
       libgl1 \
       libglu1-mesa \
       libgomp1 \
       libsm6 \
       libxext6 \
       libxcursor1 \
       libxft2 \
       libxinerama1 \
       libtk8.6 \
       libxrender1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/acoustic

COPY containers/acoustic/requirements.lock /tmp/requirements.lock

RUN python -m pip install --no-cache-dir --upgrade "pip==25.3" \
    && python -m pip install --no-cache-dir -r /tmp/requirements.lock \
    && python -m pip check \
    && python -m pip freeze --all > /opt/acoustic-environment.txt \
    && rm /tmp/requirements.lock

RUN groupadd --gid 10001 acoustic \
    && useradd --uid 10001 --gid acoustic --create-home --shell /usr/sbin/nologin acoustic

ENV HOME=/tmp \
    NUMBA_CACHE_DIR=/tmp/numba-cache \
    MPLCONFIGDIR=/tmp/matplotlib

USER acoustic
WORKDIR /workspace

CMD ["python", "--version"]
