"""
###############################################################################
#
# FRIDAY OS
#
# Event Bus
#
###############################################################################
"""

from __future__ import annotations

from collections import defaultdict


class EventBus:

    def __init__(self):

        self._listeners = defaultdict(list)

    ###########################################################################
    # Subscribe
    ###########################################################################

    def subscribe(
        self,
        event_name: str,
        callback,
    ):

        self._listeners[event_name].append(callback)

    ###########################################################################
    # Publish
    ###########################################################################

    def publish(
        self,
        event,
    ):

        for callback in self._listeners[event.name]:

            callback(event)