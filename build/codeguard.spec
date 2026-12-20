# PyInstaller spec for the codeguard CLI. Run from a venv that has codeguard installed.
from importlib.metadata import distributions

from PyInstaller.utils.hooks import collect_all, copy_metadata

datas, binaries, hiddenimports = [], [], []
for package in ("codeguard", "ast_grep_cli", "ripgrep", "pydantic_ai", "genai_prices", "google.genai"):
    package_datas, package_binaries, package_imports = collect_all(package)
    datas += package_datas
    binaries += package_binaries
    hiddenimports += package_imports

# Libraries read their own version from package metadata at import time.
for distribution in distributions():
    name = distribution.metadata["Name"]
    if name and name.lower() not in {"pyinstaller", "pyinstaller-hooks-contrib"}:
        datas += copy_metadata(name, recursive=False)

a = Analysis(
    ["entry.py"],
    datas=datas,
    binaries=binaries,
    hiddenimports=hiddenimports,
    # logfire's pydantic plugin reads pydantic's source with inspect.getsource.
    module_collection_mode={"pydantic": "pyz+py", "logfire": "pyz+py"},
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, name="codeguard", console=True, upx=False)
