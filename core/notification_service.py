"""
===============================================================================

FRIDAY OS V6

Notification Service

Central notification manager.

===============================================================================
"""

from __future__ import annotations

from collections import deque

from core.event_bus import event_bus


class NotificationService:

    def __init__(self, application):

        self.application = application
        self.hub = application.data_hub()

        self.running = False

        self.notifications = deque(maxlen=100)

    ###########################################################################
    # Initialize
    ###########################################################################

    def initialize(self):

        self.running = True

        event_bus.subscribe(
            "notify",
            self.notify,
        )

    ###########################################################################
    # Notify
    ###########################################################################

    def notify(self, payload):

        if not payload:
            return

        self.notifications.append(payload)

        self.hub.set(
            "notification.latest",
            payload,
        )

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):
        pass

    ###########################################################################
    # History
    ###########################################################################

    def history(self):

        return tuple(self.notifications)

    ###########################################################################
    # Shutdown
    ###########################################################################

    def shutdown(self):

        self.running = False

        event_bus.unsubscribe(
            "notify",
            self.notify,
        )