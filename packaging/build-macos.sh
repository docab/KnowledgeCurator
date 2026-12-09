#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

rm -rf build dist
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
python3 -m pip install -r frontend/demo_light/requirements.txt
python3 -m pip install -e .
python3 -m pip install pyinstaller

python3 -m PyInstaller \
  --noconfirm \
  --clean \
  --distpath dist \
  --workpath build \
  packaging/KnowledgeCurator.spec

rm -rf packaging/dmg-root
mkdir -p packaging/dmg-root
cp -R dist/KnowledgeCurator.app packaging/dmg-root/
ln -s /Applications packaging/dmg-root/Applications

hdiutil create \
  -volname "Knowledge Curator" \
  -srcfolder packaging/dmg-root \
  -ov \
  -format UDZO \
  dist/KnowledgeCurator.dmg

rm -rf packaging/dmg-root
