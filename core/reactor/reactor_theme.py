"""
===============================================================================

FRIDAY OS V6

Reactor Theme

Visual theme definitions for every reactor state.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from core.reactor.reactor_state import ReactorState


###############################################################################
# Theme Definition
###############################################################################

@dataclass(frozen=True)

class ReactorTheme:

    primary: str

    secondary: str

    glow: float

    pulse: float

    rotation_speed: float

    particle_speed: float

    ring_opacity: float

    transition: int


###############################################################################
# Theme Database
###############################################################################

THEMES = {

    ReactorState.OFFLINE:

        ReactorTheme(

            primary="#2A2A2A",

            secondary="#111111",

            glow=0.0,

            pulse=0.0,

            rotation_speed=0.0,

            particle_speed=0.0,

            ring_opacity=0.10,

            transition=500,

        ),

    ReactorState.BOOTING:

        ReactorTheme(

            primary="#66F7FF",

            secondary="#D9FFFF",

            glow=0.45,

            pulse=1.15,

            rotation_speed=25.0,

            particle_speed=18.0,

            ring_opacity=0.85,

            transition=800,

        ),

    ReactorState.IDLE:

        ReactorTheme(

            primary="#4FC3FF",

            secondary="#AEEBFF",

            glow=0.25,

            pulse=1.00,

            rotation_speed=8.0,

            particle_speed=6.0,

            ring_opacity=0.45,

            transition=300,

        ),

    ReactorState.MONITORING:

        ReactorTheme(

            primary="#00E5FF",

            secondary="#A8FFFF",

            glow=0.40,

            pulse=1.08,

            rotation_speed=15.0,

            particle_speed=12.0,

            ring_opacity=0.60,

            transition=250,

        ),

    ReactorState.THINKING:

        ReactorTheme(

            primary="#38FFFF",

            secondary="#FFFFFF",

            glow=0.70,

            pulse=1.25,

            rotation_speed=45.0,

            particle_speed=25.0,

            ring_opacity=0.90,

            transition=180,

        ),

    ReactorState.LISTENING:

        ReactorTheme(

            primary="#8D7BFF",

            secondary="#D7D2FF",

            glow=0.80,

            pulse=1.30,

            rotation_speed=20.0,

            particle_speed=20.0,

            ring_opacity=0.90,

            transition=180,

        ),

    ReactorState.SPEAKING:

        ReactorTheme(

            primary="#00FFD5",

            secondary="#C8FFF6",

            glow=0.85,

            pulse=1.35,

            rotation_speed=18.0,

            particle_speed=22.0,

            ring_opacity=0.90,

            transition=180,

        ),

    ReactorState.WORKING:

        ReactorTheme(

            primary="#00F5FF",

            secondary="#FFFFFF",

            glow=0.65,

            pulse=1.20,

            rotation_speed=30.0,

            particle_speed=18.0,

            ring_opacity=0.80,

            transition=220,

        ),

    ReactorState.WARNING:

        ReactorTheme(

            primary="#FFB000",

            secondary="#FFE3A6",

            glow=0.90,

            pulse=1.45,

            rotation_speed=55.0,

            particle_speed=35.0,

            ring_opacity=1.00,

            transition=150,

        ),

    ReactorState.CRITICAL:

        ReactorTheme(

            primary="#FF4040",

            secondary="#FFD0D0",

            glow=1.00,

            pulse=1.60,

            rotation_speed=90.0,

            particle_speed=50.0,

            ring_opacity=1.00,

            transition=120,

        ),

    ReactorState.ERROR:

        ReactorTheme(

            primary="#E00032",

            secondary="#FFD4DD",

            glow=1.00,

            pulse=1.70,

            rotation_speed=120.0,

            particle_speed=60.0,

            ring_opacity=1.00,

            transition=120,

        ),

    ReactorState.SHUTDOWN:

        ReactorTheme(

            primary="#3D5AFE",

            secondary="#101A40",

            glow=0.10,

            pulse=0.60,

            rotation_speed=-8.0,

            particle_speed=2.0,

            ring_opacity=0.20,

            transition=700,

        ),

    ReactorState.SLEEP:

        ReactorTheme(

            primary="#5C8CFF",

            secondary="#C7D8FF",

            glow=0.12,

            pulse=0.80,

            rotation_speed=3.0,

            particle_speed=2.0,

            ring_opacity=0.30,

            transition=500,

        ),

    ReactorState.RESTARTING:

        ReactorTheme(

            primary="#74F0FF",

            secondary="#FFFFFF",

            glow=0.60,

            pulse=1.20,

            rotation_speed=35.0,

            particle_speed=20.0,

            ring_opacity=0.80,

            transition=300,

        ),

}


###############################################################################
# Helper
###############################################################################

def theme_for(state: ReactorState) -> ReactorTheme:

    return THEMES.get(

        state,

        THEMES[ReactorState.IDLE],

    )