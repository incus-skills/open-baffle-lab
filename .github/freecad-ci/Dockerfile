# FreeCAD headless CI image.
# Built deliberately and published to GHCR; routine validation jobs consume
# the published image by immutable digest rather than installing FreeCAD.
FROM debian:testing-slim

ARG DEBIAN_FRONTEND=noninteractive
ARG FREECAD_VERSION=1.1.3+dfsg-3

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       freecad=${FREECAD_VERSION} \
       python3-pytest \
       ca-certificates \
    && actual="$(dpkg-query -W -f='${Version}' freecad)" \
    && test "$actual" = "${FREECAD_VERSION}" \
    && executable="$(command -v freecadcmd || command -v FreeCADCmd)" \
    && "$executable" --version \
    && { \
         printf 'base_image=debian:testing-slim\\n'; \
         printf 'freecad_package=%s\\n' "$actual"; \
         printf 'freecad_executable=%s\\n' "$executable"; \
         printf 'python='; python3 --version 2>&1; \
         printf 'apt_sources:\\n'; grep -RhE '^(deb |Suites:)' /etc/apt/sources.list /etc/apt/sources.list.d 2>/dev/null || true; \
         printf 'installed_packages:\\n'; dpkg-query -W -f='${binary:Package}=${Version}\\n' | sort; \
       } > /usr/local/share/freecad-ci-image-manifest.txt \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

CMD ["bash"]
