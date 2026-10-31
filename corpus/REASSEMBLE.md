# Reassembling the batteries archive

GitHub release assets are limited to 2 GiB per file. The batteries sector is
therefore uploaded as two numbered parts:

```bash
cat batteries-part00.part batteries-part01.part > batteries.tar.zst
sha256sum batteries.tar.zst
# expected:
# f8410a25664bd3f04d625b0c62379671e9869cea7ce79ad0b6a845235c2cf59c
```

The other six sector archives are single files below 2 GiB. Their checksums are
in the corresponding `.sha256` file and in `corpus/archives.json`.
