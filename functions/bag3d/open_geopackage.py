import sqlite3
from pathlib import Path


def open_geopackage(gpkg_path: Path) -> sqlite3.Connection:
    return sqlite3.connect(f"file:{gpkg_path}?mode=ro&immutable=1", uri=True)
