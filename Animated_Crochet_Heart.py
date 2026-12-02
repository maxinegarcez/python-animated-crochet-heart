# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 21:24:12 2026

@author: maxin
"""

# ============================================
# ANIMATED PURPLE CROCHET HEART
# Python | Mathematical Generative Art
# ============================================

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ============================================
# CONFIGURATION
# ============================================

plt.close("all")

fig, ax = plt.subplots(figsize=(9, 9))

background = "#08050F"

fig.patch.set_facecolor(background)
ax.set_facecolor(background)

# Purple color palette
colors = [
    "#240046",
    "#3C096C",
    "#5A189A",
    "#7B2CBF",
    "#9D4EDD"
]

# ============================================
# HEART PARAMETRIC EQUATION
# ============================================

t = np.linspace(0, 2 * np.pi, 1800)

x = 16 * np.sin(t)**3

y = (
    13 * np.cos(t)
    - 5 * np.cos(2*t)
    - 2 * np.cos(3*t)
    - np.cos(4*t)
)

# ============================================
# CROCHET THREAD GENERATION
# ============================================

n_layers = 65

scales = np.linspace(0.04, 1, n_layers)

threads = []
lines = []

for i, scale in enumerate(scales):

    phase = i * 0.65

    for j, color in enumerate(colors):

        angle = 95*t + phase + j*0.35

        xx = scale*x + 0.23*np.sin(angle)
        yy = scale*y + 0.23*np.cos(angle)

        threads.append((xx, yy))

        line, = ax.plot(
            [],
            [],
            color=color,
            linewidth=0.65,
            alpha=0.80
        )

        lines.append(line)

# ============================================
# GRAPH CONFIGURATION
# ============================================

ax.set_xlim(-19, 19)
ax.set_ylim(-20, 17)

ax.set_aspect("equal")
ax.axis("off")

plt.subplots_adjust(
    left=0,
    right=1,
    top=1,
    bottom=0
)

# ============================================
# ANIMATION PARAMETERS
# ============================================

steps_per_layer = 8

total_frames = n_layers * steps_per_layer

# ============================================
# INITIALIZATION
# ============================================

def init():

    for line in lines:
        line.set_data([], [])

    return lines

# ============================================
# ANIMATION FUNCTION
# ============================================

def animate(frame):

    current_layer = frame // steps_per_layer

    progress = (
        (frame % steps_per_layer) + 1
    ) / steps_per_layer

    for index, line in enumerate(lines):

        layer = index // len(colors)

        xx, yy = threads[index]

        if layer < current_layer:

            line.set_data(xx, yy)

        elif layer == current_layer:

            n = int(len(t) * progress)

            line.set_data(
                xx[:n],
                yy[:n]
            )

        else:

            line.set_data([], [])

    return lines

# ============================================
# RUN ANIMATION
# ============================================

ani = FuncAnimation(
    fig,
    animate,
    frames=total_frames,
    init_func=init,
    interval=25,
    blit=True,
    repeat=True,
    repeat_delay=3000
)

plt.show()