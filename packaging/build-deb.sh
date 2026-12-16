#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
version="${1:-2.1.0}"
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || exit 2
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
install -d "$stage/DEBIAN"
cat > "$stage/DEBIAN/control" <<EOF
Package: g213-rgb-studio
Version: $version
Architecture: all
Maintainer: MCG385
Depends: python3, python3-tk, g810-led, udev
Section: utils
Priority: optional
Description: Desktop RGB controller for Logitech G213
 Five-zone lighting, animations and profile management.
EOF
cat > "$stage/DEBIAN/postinst" <<'EOF'
#!/bin/sh
set -e
if [ "$1" = configure ]; then
  udevadm control --reload-rules || true
fi
EOF
cat > "$stage/DEBIAN/postrm" <<'EOF'
#!/bin/sh
set -e
udevadm control --reload-rules || true
EOF
chmod 755 "$stage/DEBIAN/postinst" "$stage/DEBIAN/postrm"
install -Dm644 G213-RGB-Studio.py "$stage/usr/lib/g213-rgb-studio/G213-RGB-Studio.py"
install -Dm755 packaging/g213-rgb-studio "$stage/usr/bin/g213-rgb-studio"
install -Dm644 packaging/g213-rgb-studio.desktop "$stage/usr/share/applications/g213-rgb-studio.desktop"
install -Dm644 packaging/g213-rgb-studio.svg "$stage/usr/share/icons/hicolor/scalable/apps/g213-rgb-studio.svg"
install -Dm644 packaging/70-g213-rgb-studio.rules "$stage/usr/lib/udev/rules.d/70-g213-rgb-studio.rules"
install -Dm644 LICENSE "$stage/usr/share/doc/g213-rgb-studio/copyright"
install -Dm644 README.md "$stage/usr/share/doc/g213-rgb-studio/README.md"
mkdir -p dist
dpkg-deb --root-owner-group --build "$stage" "dist/g213-rgb-studio_${version}_all.deb"
