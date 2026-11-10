#!/usr/bin/env bash
# Packs a built `eis` binary into an AppImage.
#
#   packaging/linux/build-appimage.sh <eis-binary> <version> <out-dir>
#
# Needs `appimagetool` on PATH (or APPIMAGETOOL pointing at it) and
# `rsvg-convert` (librsvg) to rasterise the icon. The image runs `eis`
# directly; it is a command-line tool, so the desktop entry opens a terminal.
set -euo pipefail
BIN="$1"; VERSION="$2"; OUT="$3"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APPDIR="$(mktemp -d)/EIS-Infer.AppDir"
mkdir -p "$APPDIR/usr/bin" "$APPDIR/usr/share/applications" \
  "$APPDIR/usr/share/icons/hicolor/256x256/apps" "$APPDIR/usr/share/icons/hicolor/scalable/apps"
install -m 755 "$BIN" "$APPDIR/usr/bin/eis"
install -m 644 "$HERE/eis-infer.desktop" "$APPDIR/usr/share/applications/eis-infer.desktop"
install -m 644 "$HERE/../icons/eis-infer.svg" "$APPDIR/usr/share/icons/hicolor/scalable/apps/eis-infer.svg"
rsvg-convert -w 256 -h 256 "$HERE/../icons/eis-infer.svg" \
  -o "$APPDIR/usr/share/icons/hicolor/256x256/apps/eis-infer.png"
cp "$APPDIR/usr/share/applications/eis-infer.desktop" "$APPDIR/eis-infer.desktop"
cp "$APPDIR/usr/share/icons/hicolor/256x256/apps/eis-infer.png" "$APPDIR/eis-infer.png"
cat > "$APPDIR/AppRun" <<'RUN'
#!/bin/sh
HERE="$(dirname "$(readlink -f "$0")")"
exec "$HERE/usr/bin/eis" "$@"
RUN
chmod 755 "$APPDIR/AppRun"
mkdir -p "$OUT"
ARCH=x86_64 "${APPIMAGETOOL:-appimagetool}" "$APPDIR" "$OUT/eis-infer-$VERSION-x86_64.AppImage"
