"""
===============================================================================

FRIDAY OS V6

Reactor Particle System

Manages particle movement for the Reactor.

No painting.
No Qt.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import random


###############################################################################
# Particle
###############################################################################

@dataclass
class Particle:

    angle: float

    radius: float

    speed: float

    size: float

    opacity: float

    life: float

    orbit: float


###############################################################################
# Particle System
###############################################################################

class ReactorParticles:

    def __init__(

        self,

        count: int = 60,

        inner_radius: float = 45,

        outer_radius: float = 95,

    ):

        self.inner_radius = inner_radius

        self.outer_radius = outer_radius

        self.particles = []

        for _ in range(count):

            self.particles.append(

                self._create_particle()

            )

    ###########################################################################

    def _create_particle(self):

        radius = random.uniform(

            self.inner_radius,

            self.outer_radius,

        )

        return Particle(

            angle=random.uniform(0, 360),

            radius=radius,

            speed=random.uniform(8, 40),

            size=random.uniform(1.5, 4.5),

            opacity=random.uniform(0.3, 1.0),

            life=random.uniform(3.0, 8.0),

            orbit=random.choice((-1, 1)),

        )

    ###########################################################################

    def update(

        self,

        dt: float,

        speed_multiplier: float = 1.0,

    ):

        for particle in self.particles:

            particle.life -= dt

            particle.angle += (

                particle.speed

                * particle.orbit

                * speed_multiplier

                * dt

            )

            particle.angle %= 360

            fade = min(

                particle.life,

                1.0,

            )

            particle.opacity = max(

                0.0,

                fade,

            )

            if particle.life <= 0:

                self._respawn(

                    particle,

                )

    ###########################################################################

    def _respawn(

        self,

        particle: Particle,

    ):

        particle.angle = random.uniform(

            0,

            360,

        )

        particle.radius = random.uniform(

            self.inner_radius,

            self.outer_radius,

        )

        particle.speed = random.uniform(

            8,

            40,

        )

        particle.size = random.uniform(

            1.5,

            4.5,

        )

        particle.opacity = 1.0

        particle.life = random.uniform(

            3,

            8,

        )

        particle.orbit = random.choice(

            (-1, 1),

        )

    ###########################################################################

    def positions(self):

        result = []

        for particle in self.particles:

            radians = math.radians(

                particle.angle,

            )

            x = math.cos(

                radians,

            ) * particle.radius

            y = math.sin(

                radians,

            ) * particle.radius

            result.append(

                {

                    "x": x,

                    "y": y,

                    "size": particle.size,

                    "opacity": particle.opacity,

                }

            )

        return result