"""
===============================================================================

FRIDAY OS V6

Render Cache

Caches expensive static render layers.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtGui import (
    QPixmap,
)


###############################################################################
# Cache Entry
###############################################################################


@dataclass(slots=True)
class CacheEntry:

    key: str

    width: int

    height: int

    pixmap: QPixmap


###############################################################################
# Render Cache
###############################################################################


class RenderCache:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._entries: dict[str, CacheEntry] = {}

    ###########################################################################
    # Store
    ###########################################################################

    def store(

        self,

        key: str,

        width: int,

        height: int,

        pixmap: QPixmap,

    ) -> None:

        self._entries[key] = CacheEntry(

            key,

            width,

            height,

            pixmap,

        )

    ###########################################################################
    # Get
    ###########################################################################

    def get(

        self,

        key: str,

        width: int,

        height: int,

    ) -> QPixmap | None:

        entry = self._entries.get(key)

        if entry is None:

            return None

        if entry.width != width:

            return None

        if entry.height != height:

            return None

        return entry.pixmap

    ###########################################################################
    # Exists
    ###########################################################################

    def contains(

        self,

        key: str,

        width: int,

        height: int,

    ) -> bool:

        return self.get(

            key,

            width,

            height,

        ) is not None

    ###########################################################################
    # Remove
    ###########################################################################

    def remove(

        self,

        key: str,

    ) -> None:

        self._entries.pop(

            key,

            None,

        )

    ###########################################################################
    # Clear
    ###########################################################################

    def clear(self) -> None:

        self._entries.clear()

    ###########################################################################
    # Statistics
    ###########################################################################

    def count(self) -> int:

        return len(self._entries)

    ###########################################################################
    # Debug
    ###########################################################################

    def keys(self):

        return tuple(

            self._entries.keys()

        )