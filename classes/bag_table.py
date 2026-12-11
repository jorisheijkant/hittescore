from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from lxml import etree


@dataclass(frozen=True)
class BagTable:
    archive_path: Path
    cache_path: Path
    record_tag: str
    record_parser: Callable[[etree._Element], dict | None]
