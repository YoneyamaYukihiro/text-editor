# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path


root = Path(SPECPATH)
# Use Invoke's bundled pure-Python YAML loader for Paramiko in the SSH dialog.
analysis = Analysis(
    [str(root / "text_editor.py")],
    excludes=["invoke.vendor.yaml.cyaml"],
)
archive = PYZ(analysis.pure)

exe = EXE(
    archive,
    analysis.scripts,
    [],
    exclude_binaries=True,
    name="Sora Editor",
    console=False,
    icon=str(root / "assets" / "text_editor.ico"),
    version=str(root / "version_info_sora_editor.txt"),
)

bundle = COLLECT(exe, analysis.binaries, analysis.datas, name="Sora Editor")
