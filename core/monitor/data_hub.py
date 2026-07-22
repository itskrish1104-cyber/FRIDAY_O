"""
===============================================================================

FRIDAY OS

File: data_hub.py

Purpose:
Central live data repository.

All services update the DataHub.

The UI and AI only READ from the DataHub.

===============================================================================
"""

from __future__ import annotations

from threading import RLock
from typing import Any

from core.event_bus import event_bus


class DataHub:

    """
    Central data repository.

    Services write.

    UI reads.

    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._data: dict[str, Any] = {}

        self._lock = RLock()

    ###########################################################################
    # Set
    ###########################################################################

    def set(

        self,

        key: str,

        value: Any,

    ) -> None:

        with self._lock:

            previous = self._data.get(key)

            if previous == value:

                return

            self._data[key] = value

        ###############################################################

        event_bus.publish(

            f"{key}.changed",

            value,

        )

    ###########################################################################
    # Get
    ###########################################################################

    def get(

        self,

        key: str,

        default: Any = None,

    ) -> Any:

        with self._lock:

            return self._data.get(

                key,

                default,

            )

    ###########################################################################
    # Update
    ###########################################################################

    def update(

        self,

        values: dict[str, Any],

    ) -> None:

        for key, value in values.items():

            self.set(

                key,

                value,

            )

    ###########################################################################
    # Exists
    ###########################################################################

    def exists(

        self,

        key: str,

    ) -> bool:

        with self._lock:

            return key in self._data

    ###########################################################################
    # Remove
    ###########################################################################

    def remove(

        self,

        key: str,

    ) -> None:

        with self._lock:

            if key in self._data:

                del self._data[key]

    ###########################################################################
    # Clear
    ###########################################################################

    def clear(self):

        with self._lock:

            self._data.clear()

    ###########################################################################
    # Snapshot
    ###########################################################################

    def snapshot(self) -> dict[str, Any]:

        with self._lock:

            return dict(self._data)


###############################################################################
# Singleton
###############################################################################


data_hub = DataHub()