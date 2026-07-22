"""
===============================================================================

FRIDAY OS V6

Presentation Sequence

Defines the complete startup presentation.

===============================================================================
"""

from __future__ import annotations

###############################################################################
# Startup Messages
###############################################################################

PRESENTATION_SEQUENCE = [

    ###########################################################################
    # Core
    ###########################################################################

    {
        "title": "Initializing Window",
        "description": "Preparing application shell...",
        "progress": 5,
    },

    {
        "title": "Loading Configuration",
        "description": "Reading user preferences...",
        "progress": 12,
    },

    {
        "title": "Loading Theme",
        "description": "Applying visual interface...",
        "progress": 20,
    },

    ###########################################################################
    # Engine
    ###########################################################################

    {
        "title": "Initializing Renderer",
        "description": "Preparing graphics engine...",
        "progress": 32,
    },

    {
        "title": "Initializing Event Bus",
        "description": "Connecting system events...",
        "progress": 42,
    },

    {
        "title": "Starting Performance Monitor",
        "description": "Monitoring system resources...",
        "progress": 52,
    },

    ###########################################################################
    # AI
    ###########################################################################

    {
        "title": "Initializing Memory Engine",
        "description": "Preparing long-term memory...",
        "progress": 64,
    },

    {
        "title": "Initializing Voice Engine",
        "description": "Loading speech interface...",
        "progress": 76,
    },

    {
        "title": "Starting AI Core",
        "description": "Initializing intelligence...",
        "progress": 88,
    },

    ###########################################################################
    # Workspace
    ###########################################################################

    {
        "title": "Preparing Workspace",
        "description": "Loading interface modules...",
        "progress": 96,
    },

    {
        "title": "System Ready",
        "description": "Launching FRIDAY...",
        "progress": 100,
    },

]