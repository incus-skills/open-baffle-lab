# FT17H published-chart image inventory

This inventory identifies the supplied JPG image artifacts currently recoverable from the user's ChatGPT Library. It records file identity and integrity without treating the image files as numerical acquisition exports.

All seven distinct images are 1200 × 749 pixels. The two distortion filenames are byte-identical; only one logical source image is counted.

| Chart / role | Library filename | SHA-256 |
|---|---|---|
| LIMP impedance | `ob_93fa2d_z-tw-2.jpg` | `421ab05c0a687e8be6de2d179f91f51f7f391da24be966a7fe099389ff5c06ff` |
| ARTA spectrum magnitude | `ob_5d6179_rep-tw-2.jpg` | `cea29b92fb241ba7f0daf800b8d1ca3bf6a87b4d7899a7653af36ac885cf033c` |
| ARTA magnitude and phase | `ob_2ee6ac_m-ph-tw2.jpg` | `4cc8d2955e21d96236f175908c7ceefcfb949443e4e6c7c54ca3a88c9fb3bb28` |
| ARTA harmonic distortion | `ob_c15c1d_distor-tw-2.jpg` | `c740387a29cac27eb6accfb9a3c8c8f4e3c410b34fb5d5940b0eed49b81a1ba4` |
| ARTA group delay | `ob_4eb403_grp-del-tw2.jpg` | `854a9d30d5df8ed5f86685702318a03fcba4e944142f22ae3e3a59bfd1b3c11a` |
| ARTA burst decay | `ob_4f9a53_burst-dec-tw2.jpg` | `56a27ecdf7f8640373a5c891861841cffcb531372c8802779c2af4260a79f380` |
| ARTA sonogram | `ob_b72aef_sonogram-tw2.jpg` | `1149d82e3e57ad104cd569ee2b9ecdb3d0d416eed0c023f773cd8706252c3577` |

The Library also contains `ob_c15c1d_distor-tw-2(1).jpg`; its SHA-256 is identical to the unsuffixed distortion file. It is a duplicate, not an eighth distinct chart.

## Repository availability boundary

The image bytes have been located and inspected from the Library, but are **not yet committed in this repository**. This manifest therefore does not make them available to repository clones and is not a substitute for archiving the JPGs in the project. The filenames and checksums provide a verifiable identity bridge to the Library copies while repository archival remains outstanding.

The JPGs are rendered chart representations. They are not the original ARTA/LIMP numerical acquisition files. Existing CSVs remain chart digitisation outputs, not recovered native exports.

## Provenance

The checksums were calculated from the Library JPG bytes after materialisation for inspection. Preserve the source filename and checksum if the image is copied into the repository later; verify the checksum after transfer. Do not silently recompress or resave the source image.
