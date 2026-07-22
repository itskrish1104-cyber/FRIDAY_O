"""
===============================================================================

FRIDAY OS V6

Reactor Engine

Converts system state into animation state.

===============================================================================
"""

from __future__ import annotations

import time

from core.reactor.reactor_state import ReactorState
from core.reactor.reactor_theme import theme_for
from core.reactor import reactor_math


class ReactorEngine:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, application):

        self.application = application

        self.hub = application.data_hub()

        self.state = ReactorState.BOOTING

        self.start_time = time.perf_counter()

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        elapsed = time.perf_counter() - self.start_time

        ###############################################################
        # Read DataHub
        ###############################################################

        cpu = self.hub.get(

            "system.cpu",

            0,

        )

        battery = self.hub.get(

            "battery.percent",

            100,

        )

        ai = self.hub.get(

            "ai.status",

            "Ready",

        )

        voice = self.hub.get(

            "voice.status",

            "Idle",

        )

        ###############################################################
        # State Selection
        ###############################################################

        state = ReactorState.MONITORING

        if battery < 15:

            state = ReactorState.WARNING

        if cpu > 95:

            state = ReactorState.CRITICAL

        if ai == "Thinking":

            state = ReactorState.THINKING

        if voice == "Listening":

            state = ReactorState.LISTENING

        self.state = state

        ###############################################################
        # Theme
        ###############################################################

        theme = theme_for(

            self.state,

        )

        ###############################################################
        # Animation
        ###############################################################

        pulse = reactor_math.pulse(

            elapsed,

            speed=theme.pulse,

            minimum=0.96,

            maximum=1.04,

        )

        glow = reactor_math.glow(

            elapsed,

            speed=0.75,

        )

        rotation = reactor_math.rotation(

            elapsed,

            theme.rotation_speed,

        )

        ###############################################################
        # Snapshot
        ###############################################################

        return {

            "state": self.state,

            "theme": theme,

            "pulse": pulse,

            "glow": glow,

            "rotation": rotation,

            "elapsed": elapsed,

        }