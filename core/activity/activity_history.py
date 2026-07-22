"""
===============================================================================

FRIDAY OS V6

Activity History

Stores the chronological activity history for FRIDAY.

===============================================================================
"""

from __future__ import annotations

from collections import deque

from core.activity.event import ActivityEvent


class ActivityHistory:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        max_events: int = 10000,

    ):

        self._events = deque(

            maxlen=max_events,

        )

    ###########################################################################
    # Add Event
    ###########################################################################

    def add(

        self,

        event: ActivityEvent,

    ):

        self._events.append(

            event,

        )

    ###########################################################################
    # Clear
    ###########################################################################

    def clear(self):

        self._events.clear()

    ###########################################################################
    # Count
    ###########################################################################

    def count(self):

        return len(

            self._events

        )

    ###########################################################################
    # Latest
    ###########################################################################

    def latest(

        self,

        amount: int = 20,

    ):

        return list(

            self._events

        )[-amount:]

    ###########################################################################
    # First
    ###########################################################################

    def first(

        self,

        amount: int = 20,

    ):

        return list(

            self._events

        )[:amount]

    ###########################################################################
    # All
    ###########################################################################

    def all(self):

        return list(

            self._events

        )

    ###########################################################################
    # By Category
    ###########################################################################

    def category(

        self,

        category: str,

    ):

        return [

            event

            for event in self._events

            if event.category == category

        ]

    ###########################################################################
    # By Source
    ###########################################################################

    def source(

        self,

        source: str,

    ):

        return [

            event

            for event in self._events

            if event.source == source

        ]

    ###########################################################################
    # Search
    ###########################################################################

    def search(

        self,

        keyword: str,

    ):

        keyword = keyword.lower()

        results = []

        for event in self._events:

            text = (

                event.summary()

                + " "

                + event.title

            ).lower()

            if keyword in text:

                results.append(

                    event

                )

        return results

    ###########################################################################
    # Snapshot
    ###########################################################################

    def snapshot(self):

        return [

            event.to_dict()

            for event in self._events

        ]