# -*- mode: python ; coding: utf-8 -*-

import os
from PyInstaller.utils.hooks import collect_submodules

# 👇 Project base dir
project_dir = os.path.abspath(os.getcwd())

# 👇 Entry script (main)
entry_script = os.path.join(project_dir, 'app.py')

# 👇 Hidden imports for PyQt / other libs
hidden_imports = collect_submodules('PyQt6') + collect_submodules('moviepy')

# 👇 EXCLUDED folders (not bundled into the exe)
# tools/, fonts/, venv/ will be expected to be next to the .exe after build
excludes = ['tools', 'fonts', 'venv', 'tests', 'logs', '__pycache__']

a = Analysis(
    [entry_script],
    pathex=[project_dir],
    binaries=[],
    datas=[],  # no fonts/tools included, they stay external
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excludes,
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=None)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='VideoDesigner',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,   # change to True if you want terminal for debugging
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=os.path.join(project_dir, 'ui', 'resources', 'app.ico') if os.path.exists(os.path.join(project_dir, 'ui', 'resources', 'app.ico')) else None
)
