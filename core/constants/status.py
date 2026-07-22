"""
###############################################################################
#
# FRIDAY OS
#
# Execution Status
#
###############################################################################
"""

from enum import Enum


class Status(str, Enum):

    SUCCESS = "success"

    FAILED = "failed"

    RUNNING = "running"

    WAITING = "waiting"

    CANCELLED = "cancelled"

    UNKNOWN = "unknown"