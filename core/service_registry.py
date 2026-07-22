"""
===============================================================================

FRIDAY OS V6

Service Registry

Global registry for application-wide services.

===============================================================================
"""

from __future__ import annotations

from threading import RLock
from typing import Any


class ServiceRegistry:

    """
    Global singleton registry.

    Stores exactly one instance of each service.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._services: dict[str, Any] = {}

        self._lock = RLock()

    ###########################################################################
    # Register
    ###########################################################################

    def register(
        self,
        name: str,
        service: Any,
    ) -> None:

        with self._lock:

            if name in self._services:

                raise ValueError(
                    f"Service '{name}' is already registered."
                )

            self._services[name] = service

    ###########################################################################
    # Get
    ###########################################################################

    def get(
        self,
        name: str,
    ) -> Any:

        with self._lock:

            try:

                return self._services[name]

            except KeyError:

                raise KeyError(
                    f"Unknown service '{name}'."
                ) from None

    ###########################################################################
    # Get Optional
    ###########################################################################

    def get_optional(
        self,
        name: str,
        default=None,
    ):

        with self._lock:

            return self._services.get(
                name,
                default,
            )

    ###########################################################################
    # Exists
    ###########################################################################

    def exists(
        self,
        name: str,
    ) -> bool:

        with self._lock:

            return name in self._services

    ###########################################################################
    # Remove
    ###########################################################################

    def remove(
        self,
        name: str,
    ) -> Any:

        with self._lock:

            return self._services.pop(
                name,
                None,
            )

    ###########################################################################
    # Clear
    ###########################################################################

    def clear(self):

        with self._lock:

            self._services.clear()

    ###########################################################################
    # Names
    ###########################################################################

    def names(self):

        with self._lock:

            return tuple(
                sorted(
                    self._services.keys()
                )
            )

    ###########################################################################
    # Items
    ###########################################################################

    def items(self):

        with self._lock:

            return tuple(
                self._services.items()
            )

    ###########################################################################
    # Count
    ###########################################################################

    def count(self):

        with self._lock:

            return len(
                self._services
            )

    ###########################################################################
    # Contains
    ###########################################################################

    def __contains__(
        self,
        name: str,
    ):

        return self.exists(name)

    ###########################################################################
    # Length
    ###########################################################################

    def __len__(self):

        return self.count()


###############################################################################
# Singleton
###############################################################################

service_registry = ServiceRegistry()