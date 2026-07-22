"""
===============================================================================

FRIDAY OS V6

AI Reactor Renderer

Version : 1.0

Purpose
-------
Owns every pixel rendered by the ReactorWidget.

The widget itself never draws.

Render Pipeline

Background
↓
Grid
↓
Glow
↓
Rings
↓
Radar
↓
Nodes
↓
Core
↓
HUD

===============================================================================
"""

from __future__ import annotations

import math
import time
from PySide6.QtGui import QPainterPath

from PySide6.QtCore import (
    QPointF,
    QRectF,
    Qt,
)

from PySide6.QtGui import (
    QColor,
    QBrush,
    QFont,
    QPainter,
    QPen,
    QRadialGradient,
)

###############################################################################
# Colors
###############################################################################

BACKGROUND_COLOR = QColor(5, 8, 14)

GRID_COLOR = QColor(0, 160, 220, 35)

CYAN = QColor(0,255,255)

###############################################################################
# Geometry
###############################################################################

GRID_SPACING = 40

CORE_RING = 60
INNER_RING = 100
MID_RING = 145
OUTER_RING = 195

NODE_RADIUS = 145
RADAR_LENGTH = 210

###############################################################################
# Animation
###############################################################################

ROTATION_SPEED = 45.0
NODE_SPEED = 18.0
PULSE_SPEED = 2.0

###############################################################################
# Ring Segments
###############################################################################

SEGMENT_GAP = 8

###############################################################################
# Energy
###############################################################################

ENERGY_ARCS = 12


PARTICLE_COUNT = 24
PARTICLE_SIZE = 3



class ReactorRenderer:

    ###########################################################################
    # Constructor
    ###########################################################################
    def __init__(self):

    ###############################################################
    # Animation
    ###############################################################

       self.rotation = 0.0
       self.rotation2 = 0.0
       self.core_pulse = 0.0

       self.last_time = time.perf_counter()

    ###############################################################
    # FPS
    ###############################################################

       self.frames = 0
       self.fps = 0
       self.fps_timer = time.perf_counter()

    ###############################################################
    # Widget State
    ###############################################################

       self.widget = None
       self.painter = None

       self.width = 0
       self.height = 0
       self.center = QPointF()

    ###############################################################
    # Resource Cache
    ###############################################################

       self._pens = {}
       self._brushes = {}
       self._fonts = {}

       self._gradient = None
       self._gradient_radius = -1

       self._build_resources()

       self.rotation_outer = 0.0
       self.rotation_inner = 0.0
       self.rotation_core = 0.0

       self.shockwave = 0.0

       self.float_offset = 0.0
       self.float_phase = 0.0


            ###################################################################
    # Resource Cache
    ###################################################################

    def _build_resources(self):

    ###############################################################
    # Pens
    ###############################################################

       self._pens["grid"] = QPen(GRID_COLOR,1)

       self._pens["core"] = QPen(QColor(0,255,255),2)

       self._pens["inner"] = QPen(QColor(0,220,255),2)
  
       self._pens["middle"] = QPen(QColor(0,180,255,140),2)

       self._pens["outer"] = QPen(QColor(0,255,180),2)

       self._pens["crosshair"] = QPen(
        QColor(0,255,255,45),
        1
    )

       self._pens["debug"] = QPen(
        CYAN,
        1
    )

    ###############################################################
    # Brushes
    ###############################################################

       self._brushes["node"] = QBrush(CYAN)
  
       self._brushes["pulse"] = QBrush(
        QColor(0,220,255,120)
    )

       self._brushes["core"] = QBrush(
        QColor(220,255,255)
    )

    ###############################################################
    # Fonts
    ###############################################################

       font = QFont("Consolas")

       font.setPointSize(10)

       self._fonts["debug"] = font

    ###########################################################################
    # Update Animation
    ###########################################################################

    def update(self):

        now = time.perf_counter()

        delta = now - self.last_time

        self.last_time = now

        ###############################################################

        self.rotation += delta * ROTATION_SPEED

        self.rotation += delta * 45.0

        self.rotation_outer += delta * 18.0
        self.rotation_inner -= delta * 28.0
        self.rotation_core += delta * 65.0

        self.rotation2 -= delta * NODE_SPEED

        self.core_pulse += delta * PULSE_SPEED

        self.rotation += delta * ROTATION_SPEED

        self.float_phase += delta * 0.8

        self.float_offset = math.sin(
    self.float_phase
) * 6

        ###############################################################

        if self.rotation >= 360:

            self.rotation -= 360

        if self.rotation2 <= -360:

            self.rotation2 += 360

        ###############################################################
        # FPS Counter
        ###############################################################

        self.frames += 1

        if now - self.fps_timer >= 1:

            self.fps = self.frames

            self.frames = 0

            self.fps_timer = now


        

    ###########################################################################
    # Render
    ###########################################################################

    def render(

        self,

        widget,

        event,

    ):

        self.widget = widget

        self.width = widget.width()

        self.height = widget.height()

        size = min(self.width, self.height)

        self.radius = size * 0.42 

        self.center = QPointF(

            self.width / 2,

            self.height / 2 + self.float_offset,

        )
        self.core_ring = self.radius * 0.28
        self.inner_ring = self.radius * 0.47
        self.mid_ring = self.radius * 0.68
        self.outer_ring = self.radius * 0.92

        self.node_radius = self.mid_ring
        self.radar_length = self.outer_ring + 20

        ###############################################################

        self.painter = QPainter(widget)

        self.painter.setRenderHints(

         QPainter.Antialiasing
         | QPainter.TextAntialiasing
         | QPainter.SmoothPixmapTransform,

    True,

)

        ###############################################################

        self._begin_frame()

        self._draw_background()

        self._draw_grid()

        self._draw_glow()

        self._draw_shockwave()

        self._draw_rings()

        self._draw_particles()

        self._draw_radar()

        self._draw_energy_arcs()

        self._draw_nodes()

        self._draw_core()

        self._draw_hud()

        self._draw_debug()

        self._end_frame()

        ###############################################################

        self.painter.end()

    ###########################################################################
    # Begin Frame
    ###########################################################################

    def _begin_frame(self):

        self.painter.save()

    ###########################################################################
    # End Frame
    ###########################################################################

    def _end_frame(self):

        self.painter.restore()

        ###########################################################################
    # Background
    ###########################################################################

    def _draw_background(self):

        self.painter.fillRect(

            self.widget.rect(),

            BACKGROUND_COLOR,

        )

    ###############################################################################
# Grid
###############################################################################

    def _draw_grid(self):

        self.painter.setPen(self._pens["grid"])

    # Vertical Lines
        for x in range(0, self.width + GRID_SPACING, GRID_SPACING):
           self.painter.drawLine(
            x,
            0,
            x,
            self.height,
        )

    # Horizontal Lines
        for y in range(0, self.height + GRID_SPACING, GRID_SPACING):
           self.painter.drawLine(
            0,
            y,
            self.width,
            y,
        )

    ###############################################################

        circle_pen = QPen(
        QColor(0,255,255,25),
        1,
    )

        self.painter.setPen(circle_pen)

        radius = GRID_SPACING * 2

        while radius <= 320:

           self.painter.drawEllipse(
            self.center,
            radius,
            radius,
        )

           radius += GRID_SPACING

    ###############################################################

        self.painter.setPen(
        self._pens["crosshair"]
    )

        self.painter.drawLine(
        int(self.center.x()),
        0,
        int(self.center.x()),
        self.height,
    )

        self.painter.drawLine(
         0,
        int(self.center.y()),
        self.width,
        int(self.center.y()),
    )

###############################################################################
# Bloom Glow
###############################################################################

    def _draw_glow(self):

       self.painter.save()

       radius = self.outer_ring + 60

       gradient = QRadialGradient(
        self.center,
        radius,
    )

       gradient.setColorAt(
        0.00,
        QColor(0,255,255,55),
    )

       gradient.setColorAt(
        0.18,
        QColor(0,220,255,35),
    )

       gradient.setColorAt(
        0.45,
        QColor(0,180,255,15),
    )

       gradient.setColorAt(
        1.00,
        QColor(0,0,0,0),
    )

       self.painter.setPen(Qt.NoPen)
       self.painter.setBrush(QBrush(gradient))

       self.painter.drawEllipse(
        self.center,
        radius,
        radius,
    )

       self.painter.restore()
 
    ###############################################################################
# Rings
###############################################################################

    def _draw_rings(self):
       
       ring_glow = 140 + int(
    60 * math.sin(self.core_pulse * 0.8)
)

       inner_glow = 120 + int(
    40 * math.sin(self.core_pulse * 1.3 + 1.2)
)

       outer_glow = 90 + int(
    35 * math.sin(self.core_pulse * 0.6 + 2.5)
)

       rings = (

    (
        self.core_ring,
        self._pens["core"],
        QColor(0,255,255,ring_glow),
        self.rotation_core,
        18,
    ),

    (
        self.inner_ring,
        self._pens["inner"],
        QColor(0,220,255,inner_glow),
        self.rotation_inner,
        26,
    ),

    (
        self.mid_ring,
        self._pens["middle"],
        QColor(0,180,255,140),
        self.rotation,
        22,
    ),

    (
        self.outer_ring,
        self._pens["outer"],
        QColor(0,255,180,outer_glow),
        self.rotation_outer,
        38,
    ),
)

       for radius, pen, color, rotation, segment in rings:

        self.painter.save()

        self.painter.translate(self.center)

        self.painter.rotate(rotation)

        self._draw_segmented_ring(

            radius,

            pen,

            segment,

        )

        self._draw_ring_marker(

            radius,

            color,

        )

        self.painter.restore()



###############################################################################
# Energy Lightning
###############################################################################

    def _draw_energy_arcs(self):

     self.painter.save()
     self.painter.translate(self.center)

     spacing = 360 / ENERGY_ARCS

     for i in range(ENERGY_ARCS):

        angle = self.rotation * 1.4 + i * spacing

        p1 = self._polar_point(
            self.inner_ring,
            angle,
        )

        p2 = self._polar_point(
            self.mid_ring,
            angle + 18,
        )

        mid = QPointF(
            (p1.x() + p2.x()) * 0.5,
            (p1.y() + p2.y()) * 0.5,
        )

        # Offset the control point so the line becomes curved
        offset = self._polar_point(
            18,
            angle + 90,
        )

        control = QPointF(
            mid.x() + offset.x(),
            mid.y() + offset.y(),
        )

        path = QPainterPath(p1)
        path.quadTo(control, p2)

        alpha = 70 + int(
            50 * abs(
                math.sin(
                    self.core_pulse + i
                )
            )
        )

        pen = QPen(
            QColor(0, 255, 255, alpha),
            2,
        )

        pen.setCapStyle(Qt.RoundCap)

        self.painter.setPen(pen)

        self.painter.drawPath(path)

        highlight = QPen(
    QColor(255, 255, 255, 40),
    1,
)

     self.painter.setPen(highlight)
     self.painter.drawPath(path)

     self.painter.restore()


       ###############################################################################
# Polar Coordinate
###############################################################################

    def _polar_point(
    self,
    radius: float,
    angle: float,
) -> QPointF:

       rad = math.radians(angle)

       return QPointF(

        math.cos(rad) * radius,

        math.sin(rad) * radius,

    )
            ###########################################################################
    # Radar Sweep
    ###########################################################################

    def _draw_radar(self):

        self.painter.save()

        self.painter.translate(self.center)

        self.painter.rotate(self.rotation)

        ###############################################################

        for i in range(35):

            alpha = max(

                0,

                130 - i * 4,

            )

            pen = QPen(

                QColor(

                    0,

                    255,

                    255,

                    alpha,

                )

            )

            pen.setWidth(2)

            self.painter.setPen(pen)

            length = RADAR_LENGTH - i * 5

            self.painter.drawLine(

                0,

                0,

                length,

                0,

            )

        self.painter.restore()

    ###########################################################################
    # Nodes
    ###########################################################################

    def _draw_nodes(self):

        nodes = []

        ###############################################################

        for i in range(18):

            angle = math.radians(

                i * 20 +

                self.rotation2

            )

            x = self.center.x() + math.cos(angle) * NODE_RADIUS

            y = self.center.y() + math.sin(angle) * NODE_RADIUS

            nodes.append(

                QPointF(x, y)

            )

        ###############################################################
        # Connections
        ###############################################################

        pen = QPen(

            QColor(

                0,

                220,

                255,

                80,

            )

        )

        pen.setWidth(1)

        self.painter.setPen(pen)

        for i in range(len(nodes)):

            self.painter.drawLine(

                nodes[i],

                nodes[(i + 1) % len(nodes)],

            )

        ###############################################################
        # Nodes
        ###############################################################

        self.painter.setPen(Qt.NoPen)

        self.painter.setBrush(

            QColor(

                0,

                255,

                255,

            )

        )

        for point in nodes:

            self.painter.drawEllipse(

                point,

                5,

                5,

            )


###############################################################################
# Orbit Particles + Motion Trails
###############################################################################

    def _draw_particles(self):

     self.painter.save()
     self.painter.translate(self.center)

     self.painter.setPen(Qt.NoPen)

     spacing = 360 / PARTICLE_COUNT

     for i in range(PARTICLE_COUNT):

        base_angle = self.rotation * 0.7 + i * spacing

        radius = self.outer_ring + 18

        # Draw fading trail
        for trail in range(6):

            angle = math.radians(base_angle - trail * 3)

            x = math.cos(angle) * radius
            y = math.sin(angle) * radius

            alpha = max(15, 120 - trail * 20)

            size = PARTICLE_SIZE - trail * 0.35

            if size <= 0:
                continue

            self.painter.setBrush(
                QColor(0, 255, 255, alpha)
            )

            self.painter.drawEllipse(
                QPointF(x, y),
                size,
                size,
            )

     self.painter.restore()

    ###########################################################################
    # Core
    ###########################################################################

    ###############################################################################
# Core
###############################################################################

    def _draw_core(self):

        pulse = (

    18

    + math.sin(self.core_pulse) * 3

    + math.sin(self.float_phase * 2.3) * 1.5

)

        self.painter.save()

        self.painter.setPen(Qt.NoPen)

    # Outer Glow
        self.painter.setBrush(QColor(0, 255, 255, 25))
        self.painter.drawEllipse(
        self.center,
        pulse + 42,
        pulse + 42,
    )

    # Middle Glow
        self.painter.setBrush(QColor(0, 220, 255, 50))
        self.painter.drawEllipse(
        self.center,
        pulse + 30,
        pulse + 30,
    )

    # Inner Glow
        self.painter.setBrush(QColor(0, 220, 255, 120))
        self.painter.drawEllipse(
        self.center,
        pulse + 15,
        pulse + 15,
    )

    # Bright Core
        self.painter.setBrush(QColor(235, 255, 255))
        self.painter.drawEllipse(
        self.center,
        pulse,
        pulse,
    )

        self.painter.restore()

        pulse_radius = pulse + 32

        self.painter.setPen(
    QPen(
        QColor(0, 255, 255, 90),
        2,
    )
)

        self.painter.setBrush(Qt.NoBrush)

        self.painter.drawEllipse(
    self.center,
    pulse_radius,
    pulse_radius,
)
        
###############################################################################
# HUD Overlay
###############################################################################

    def _draw_hud(self):

     self.painter.save()

     self.painter.translate(self.center)

     print(type(self.float_phase), self.float_phase)

     self.painter.rotate(-self.rotation * 0.35 + math.sin(self.float_phase) * 2)
 
     pen = QPen(
        QColor(0, 255, 255, 35),
        1,
    )

     self.painter.setPen(pen)

     self.painter.setBrush(Qt.NoBrush)

     radius = self.outer_ring + 34

    # Outer HUD Ring
     self.painter.drawEllipse(
        QPointF(0, 0),
        radius,
        radius,
    )

    # Tick Marks
     for angle in range(0, 360, 12):

        p1 = self._polar_point(
            radius,
            angle,
        )

        p2 = self._polar_point(
            radius + 8,
            angle,
        )

        self.painter.drawLine(
            p1,
            p2,
        )
     small_pen = QPen(
    QColor(0,255,255,40),
    1,
)

     self.painter.setPen(small_pen)

     self.painter.drawEllipse(

    QPointF(0,0),

    self.inner_ring * 0.72,

    self.inner_ring * 0.72,

)

     self.painter.restore()

     pen = QPen(
    QColor(0, 255, 255, 50),
    2,
)

     self.painter.setPen(pen)

     size = self.outer_ring + 60

     corner = 18

# Top Left
     self.painter.drawLine(-size, -size, -size + corner, -size)
     self.painter.drawLine(-size, -size, -size, -size + corner)

# Top Right
     self.painter.drawLine(size, -size, size - corner, -size)
     self.painter.drawLine(size, -size, size, -size + corner)

# Bottom Left
     self.painter.drawLine(-size, size, -size + corner, size)
     self.painter.drawLine(-size, size, -size, size - corner)

# Bottom Right
     self.painter.drawLine(size, size, size - corner, size)
     self.painter.drawLine(size, size, size, size - corner) 


    ###########################################################################
    # Debug
    ###########################################################################

    def _draw_debug(self):

        self.painter.setPen(

            QColor(

                0,

                255,

                255,

            )

        )

        ###############################################################

        self.painter.drawText(

            20,

            30,

            f"FPS : {self.fps}",

        )

        ###############################################################

        self.painter.drawText(

            20,

            50,

            f"Rotation : {int(self.rotation)}°",

        )

        ###############################################################

        self.painter.drawText(

            20,

            70,

            f"Renderer : V1",

        )

        ###############################################################

        self.painter.drawText(

            20,

            90,

            f"Nodes : 18",

        )

        ###############################################################

        self.painter.drawText(

            20,

            110,

            f"Resolution : {self.width} × {self.height}",

        )

    ###########################################################################
    # Public API
    ###########################################################################

    def reset(self):

        """
        Reset animation state.
        """

        self.rotation = 0.0

        self.rotation2 = 0.0

        self.core_pulse = 0.0

        self.frames = 0

        self.fps = 0

        self.last_time = time.perf_counter()

        self.fps_timer = self.last_time

    ###########################################################################
    # Resize Notification
    ###########################################################################

    def resize(self, width: int, height: int):

        """
        Called by the widget when its size changes.
        Reserved for future cache rebuilding.
        """

        self.width = width

        self.height = height

        self._gradient = None
        self._gradient_radius = -1

        self.center = QPointF(

            width / 2,

            height / 2,

        )


        ###################################################################
    # Glow Gradient Cache
    ###################################################################

    def _get_glow_gradient(self, radius):

        if (
            self._gradient is not None
            and self._gradient_radius == radius
        ):
            return self._gradient

        gradient = QRadialGradient(
            self.center,
            radius
        )

        gradient.setColorAt(
            0.0,
            QColor(0,255,255,70)
        )

        gradient.setColorAt(
            0.35,
            QColor(0,200,255,35)
        )

        gradient.setColorAt(
            0.70,
            QColor(0,120,255,10)
        )

        gradient.setColorAt(
            1.00,
            QColor(0,0,0,0)
        )

        self._gradient = gradient
        self._gradient_radius = radius

        return gradient
    

    ###############################################################################
# Circle Helper
###############################################################################

    def _draw_circle(
    self,
    radius: float,
    pen: QPen,
):

       self.painter.setPen(pen)
       self.painter.setBrush(Qt.NoBrush)

       self.painter.drawEllipse(
        QPointF(0, 0),
        radius,
        radius,
    )
       
###############################################################################
# Draw Arc
###############################################################################

    def _draw_arc(

    self,

    radius: float,

    start: float,

    span: float,

    pen: QPen,

):

      rect = QRectF(

        -radius,

        -radius,

        radius * 2,

        radius * 2,

    )

      self.painter.setPen(pen)

      self.painter.setBrush(Qt.NoBrush)

      self.painter.drawArc(

        rect,

        int(start * 16),

        int(span * 16),

    )
       
    ###############################################################################
# Ring Marker
###############################################################################

    def _draw_ring_marker(
    self,
    radius: float,
    color: QColor,
):

       self.painter.setPen(Qt.NoPen)
       alpha = 160 + int(
    80 * abs(
        math.sin(
            self.core_pulse
        )
    )
)

       self.painter.setBrush(

    QColor(

        color.red(),

        color.green(),

        color.blue(),

        alpha,

    )

)

       self.painter.drawEllipse(

        QPointF(radius, 0),

        6,

        6,

    )
       
    ###############################################################################
# Segmented Ring Constants
###############################################################################



###############################################################################
# Segmented Ring
###############################################################################

    def _draw_segmented_ring(

    self,

    radius: float,

    pen: QPen,

    segment: float,

):

       angle = 0

       while angle < 360:

          self._draw_arc(

            radius,

            angle,

            segment,

            pen,

        )

          angle += segment + SEGMENT_GAP

###############################################################################
# Polar Coordinate Helper
###############################################################################

    def _polar_point(
    self,
    radius: float,
    angle: float,
):

      rad = math.radians(angle)

      return QPointF(

        math.cos(rad) * radius,

        math.sin(rad) * radius,

    )

    ###############################################################################
# Energy Arcs
###############################################################################

###############################################################################
# Energy Shockwave
###############################################################################

    def _draw_shockwave(self):

     alpha = max(
        0,
        120 - int(self.shockwave * 0.4),
    )

     if alpha <= 0:
        return

     self.painter.save()

     self.painter.setPen(
        QPen(
            QColor(0, 255, 255, alpha),
            2,
        )
    )

     self.painter.setBrush(Qt.NoBrush)

     self.painter.drawEllipse(
        self.center,
        self.shockwave,
        self.shockwave,
    )

     self.painter.restore()

