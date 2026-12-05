# FT17H published chart source images

Place the seven original JPG files in this directory without renaming or recompressing them:

- `ob_93fa2d_z-tw-2.jpg` — LIMP impedance
- `ob_5d6179_rep-tw-2.jpg` — ARTA spectrum magnitude
- `ob_2ee6ac_m-ph-tw2.jpg` — ARTA magnitude and phase
- `ob_c15c1d_distor-tw-2.jpg` — ARTA harmonic distortion
- `ob_4eb403_grp-del-tw2.jpg` — ARTA group delay
- `ob_4f9a53_burst-dec-tw2.jpg` — ARTA burst decay
- `ob_b72aef_sonogram-tw2.jpg` — ARTA sonogram

These are published chart images, not the underlying numerical acquisition files. Preserve the original bytes. The corresponding Markdown records should embed them using relative paths from their own location, for example:

```markdown
![Published ARTA burst-decay chart](source-images/ob_4f9a53_burst-dec-tw2.jpg)
```

The recovered Library copies were checksum-verified against the existing source-image inventory before this directory was created. Do not add the duplicate distortion copy.
