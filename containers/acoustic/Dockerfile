# CPU-first, headless acoustic modelling environment.
# The published image digest is the immutable record of the resolved environment.
FROM python:3.12-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MPLBACKEND=Agg

# Gmsh uses its official Linux no-X package. ElectroacouPy's package
# initialisation imports tkinter unconditionally, so retain the minimal Tk
# runtime and its apt-managed shared-library dependencies. No display server,
# OpenGL stack or FLTK runtime is installed.
RUN apt-get update \
    && apt-get install --no-install-recommends -y \
       libgomp1 \
       libtk8.6 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/acoustic

COPY containers/acoustic/requirements.lock /tmp/requirements.lock

RUN python -m pip install --no-cache-dir --upgrade "pip==25.3" \
    && python -m pip install --no-cache-dir \
       --extra-index-url https://gmsh.info/python-packages-dev-nox \
       -r /tmp/requirements.lock \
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
