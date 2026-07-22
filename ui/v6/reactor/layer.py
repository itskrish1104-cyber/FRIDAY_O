"""
===============================================================================

FRIDAY OS V6

Render Layer

Base class for every renderer layer.

===============================================================================
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from PySide6.QtGui import QPainter

from ui.v6.reactor.render_state import RenderState


class Layer(ABC):

    """
    Base render layer.

    Every visual layer in FRIDAY inherits from this class.

    The renderer calls render() every frame.

    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.enabled = True

    ###########################################################################
    # Render
    ###########################################################################

    @abstractmethod
    def render(
        self,
        painter: QPainter,
        state: RenderState,
    ) -> None:
        """
        Draw this layer.
        """
        pass

    ###########################################################################
    # Update
    ###########################################################################

    def update(
        self,
        state: RenderState,
    ) -> None:
        """
        Optional animation update.

        Most layers don't need this.
        """
        return

    ###########################################################################
    # Visibility
    ###########################################################################

    def show(self):

        self.enabled = True

    def hide(self):

        self.enabled = False

    def toggle(self):

        self.enabled = not self.enabled