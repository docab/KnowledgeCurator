# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path
from PyInstaller.utils.hooks import collect_all

project_root = Path(SPECPATH).parent

datas = [
    (str(project_root / "frontend" / "demo_light"), "frontend/demo_light"),
    (str(project_root / "knowledge_storm"), "knowledge_storm"),
]
binaries = []
hiddenimports = []

for package in ("streamlit", "streamlit_card", "streamlit_extras", "streamlit_float", "streamlit_option_menu", "st_pages"):
    try:
        package_datas, package_binaries, package_hiddenimports = collect_all(package)
        datas += package_datas
        binaries += package_binaries
        hiddenimports += package_hiddenimports
    except Exception:
        pass

a = Analysis(
    [str(project_root / "packaging" / "launch_macos.py")],
    pathex=[str(project_root)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="KnowledgeCurator",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="KnowledgeCurator",
)

app = BUNDLE(
    coll,
    name="KnowledgeCurator.app",
    bundle_identifier="org.docab.knowledgecurator",
    info_plist={
        "CFBundleName": "KnowledgeCurator",
        "CFBundleDisplayName": "Knowledge Curator",
        "CFBundleShortVersionString": "1.1.1",
        "CFBundleVersion": "1.1.1",
        "NSHighResolutionCapable": True,
    },
)
