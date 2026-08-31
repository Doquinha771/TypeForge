# -*- mode: python ; coding: utf-8 -*-

<<<<<<< HEAD
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

datas = [("assets", "assets")]
=======
from pathlib import Path
from PyInstaller.utils.hooks import collect_submodules

assets = Path("assets")
datas = []
for name in ("icon.png", "idle.png", "running.gif"):
    path = assets / name
    if path.exists():
        datas.append((str(path), "assets"))
>>>>>>> fb11a00 (Hotfix 2.0.1)

hiddenimports = [
    "webview",
    "webview.platforms.edgechromium",
    "webview.platforms.winforms",
    "pynput.keyboard._win32",
    "pynput.mouse._win32",
    "PIL.Image",
<<<<<<< HEAD
=======
    "PIL.ImageChops",
>>>>>>> fb11a00 (Hotfix 2.0.1)
    "PIL.ImageOps",
    "PIL.ImageEnhance",
    "PIL.ImageFilter",
    "PIL.ImageSequence",
]

<<<<<<< HEAD
# pywebview dynamically chooses the Windows renderer.
hiddenimports += collect_submodules("webview.platforms")

excludes = [
    "PySide6",
    "PyQt5",
    "PyQt6",
    "tkinter",
    "numpy",
    "pandas",
    "scipy",
    "matplotlib",
    "IPython",
    "jupyter",
    "pytest",
    "selenium",
=======
hiddenimports += collect_submodules("webview.platforms")

excludes = [
    "PySide6", "PyQt5", "PyQt6", "tkinter",
    "numpy", "pandas", "scipy", "matplotlib",
    "IPython", "jupyter", "pytest", "selenium",
>>>>>>> fb11a00 (Hotfix 2.0.1)
]

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excludes,
    noarchive=False,
    optimize=2,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="TypeForge",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    icon="assets/icon.ico",
    console=False,
    disable_windowed_traceback=False,
)
