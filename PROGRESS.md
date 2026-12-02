null

## 2026-12-02 — ElectroacouPy Tk runtime dependency

### Hosted failure diagnosis

- Inspected the complete log for workflow run 15. The image build and Python package installation completed, including installation of `gmsh==5.0.0.dev20261202+nox`.
- The smoke test then failed while importing `electroacPy.acousticSim.bem`. Python first executed ElectroacouPy's top-level `__init__.py`, which imported `loudspeakerSystem.py` and then `electroAcousticDriver.py`; the latter imports `tkinter` unconditionally.
- The missing `libtk8.6.so` therefore belongs to ElectroacouPy's current package initialisation path. It is not evidence that the Gmsh no-X wheel requires Tk.

### Change and boundary

- Restored Debian's `libtk8.6` runtime package in the Docker image, allowing apt to resolve its native shared-library dependencies.
- Kept Gmsh on the official no-X package. No display server, OpenGL stack or FLTK runtime is intentionally installed.
- Updated the environment documentation to distinguish Gmsh's headless packaging from ElectroacouPy's Tk import-time requirement.
- This is a dependency correction only. The next hosted run must establish whether the minimal Tk runtime closure is sufficient; no solver or acoustic validation is claimed.
