"""
###############################################################################
#
# FRIDAY OS
#
# Event Names
#
###############################################################################
"""

from enum import Enum


class Event(str, Enum):

    COMMAND_RECEIVED = "command_received"

    COMMAND_PARSED = "command_parsed"

    PLAN_CREATED = "plan_created"

    EXECUTION_STARTED = "execution_started"

    EXECUTION_FINISHED = "execution_finished"

    RESPONSE_CREATED = "response_created"

    ERROR = "error"