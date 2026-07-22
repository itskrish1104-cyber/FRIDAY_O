"""
===============================================================================

FRIDAY OS V6

Event Bus

Central communication hub for the operating system.

Everything communicates through events.

===============================================================================
"""

from __future__ import annotations

from collections import defaultdict
from collections import deque

from threading import RLock

from typing import Any
from typing import Callable


class EventBus:

    """
    Global publish / subscribe system.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._subscribers = defaultdict(list)

        self._history = deque(maxlen=250)

        self._lock = RLock()

        self._publish_count = 0

    ###########################################################################
    # Subscribe
    ###########################################################################

    def subscribe(

        self,

        event: str,

        callback: Callable[[Any], None],

    ) -> None:

        with self._lock:

            if callback not in self._subscribers[event]:

                self._subscribers[event].append(callback)

    ###########################################################################
    # Subscribe Once
    ###########################################################################

    def once(

        self,

        event: str,

        callback: Callable[[Any], None],

    ):

        def wrapper(data):

            self.unsubscribe(event, wrapper)

            callback(data)

        self.subscribe(event, wrapper)

    ###########################################################################
    # Unsubscribe
    ###########################################################################

    def unsubscribe(

        self,

        event: str,

        callback: Callable[[Any], None],

    ) -> None:

        with self._lock:

            if callback in self._subscribers[event]:

                self._subscribers[event].remove(callback)

    ###########################################################################
    # Publish
    ###########################################################################

    def publish(

        self,

        event: str,

        data: Any = None,

    ) -> None:

        with self._lock:

            callbacks = tuple(

                self._subscribers[event]

            )

            wildcard = tuple(

                self._subscribers["*"]

            )

            self._history.append(

                (

                    event,

                    data,

                )

            )

            self._publish_count += 1

        for callback in callbacks:

            try:

                callback(data)

            except Exception as error:

                print(

                    f"[EventBus] {event}: {error}"

                )

        for callback in wildcard:

            try:

                callback(

                    event,

                    data,

                )

            except Exception as error:

                print(

                    f"[EventBus *] {event}: {error}"

                )

    ###########################################################################
    # Clear
    ###########################################################################

    def clear(self):

        with self._lock:

            self._subscribers.clear()

            self._history.clear()

            self._publish_count = 0

    ###########################################################################
    # Subscribers
    ###########################################################################

    def subscribers(

        self,

        event: str,

    ):

        with self._lock:

            return tuple(

                self._subscribers[event]

            )

    ###########################################################################
    # History
    ###########################################################################

    def history(self):

        with self._lock:

            return tuple(

                self._history

            )

    ###########################################################################
    # Publish Count
    ###########################################################################

    @property

    def publish_count(self):

        return self._publish_count

    ###########################################################################
    # Events
    ###########################################################################

    def events(self):

        with self._lock:

            return tuple(

                sorted(

                    self._subscribers.keys()

                )

            )


###############################################################################
# Singleton
###############################################################################

event_bus = EventBus()