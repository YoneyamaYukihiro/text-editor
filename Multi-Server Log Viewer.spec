# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path


root = Path(SPECPATH)
# Invoke's optional accelerator imports the top-level yaml._yaml extension.
# Use its bundled pure-Python loader so a partial external YAML package cannot break startup.
analysis = Analysis(
    [str(root / "ssh_log_viewer.py")],
    excludes=["invoke.vendor.yaml.cyaml"],
)
archive = PYZ(analysis.pure)

exe = EXE(
    archive,
    analysis.scripts,
    [],
    exclude_binaries=True,
    name="Multi-Server Log Viewer",
    console=False,
    icon=str(root / "assets" / "ssh_log_viewer.ico"),
    version=str(root / "version_info_ssh_log_viewer.txt"),
)

bundle = COLLECT(exe, analysis.binaries, analysis.datas, name="Multi-Server Log Viewer")
