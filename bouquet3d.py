# My 3D ASCII Flower Bouquet
# Created while learning Python

import math 
import os
import random
import shutil
import sys
import time

# ANIMATION SETTINGS 
FPS = 24
SPIN_SPEED = 0.6
TILT = 0.30
CAM_DIST = 4.0

# MY PERSONAL MESSAGE 
MESSAGE = "I love you forever ♥️"

# FLOATING HEARTS 
NUM_HEARTS = 18 

# FLOWER COLORS
PINK = [125, 162, 168, 205, 211, 218, 225] 
BABY_BLUE = [24, 31, 38, 75, 111, 117, 153]
PURPLE = [54, 55, 91, 97,133, 140, 183] 
WHITE= [244, 248, 251, 254, 255, 231]
LIGHT_GREEN = [22, 28, 34, 35, 71, 78, 114, 157] 
BURGUNDy = [52, 53, 88, 89, 125, 161, 168] 

# FLOWER CENTER AND BOUQUET DETAILS 
GOLD_CENTER = [94, 136, 178, 214, 220] 
DARK_CENTER = [52, 58, 96, 130, 136]
GREENS = [22, 28, 34, 35, 71, 77, 114]
PAPER = [101, 144, 187, 223, 230, 231]
RIBBON = [88, 125, 161, 197, 204, 211]
HEART_COLORS = [161, 197, 204, 205, 211, 218]
MSG_COLORS = [161, 168, 205, 211, 218, 225, 218, 211, 205, 168]

# ASCII SHADING
SHADE = ".:-=+*%@"
PETAL_SHADE = "+*#%"
RESET = "\033[0m"

# 3D LIGHTING
PIVOT_Y = 0.2 
_L = (-0.45, 0.6 0.66) 
_n = math.sqrt(sum(v * v for v in _L))
LX, LY, LZ = (v / _n for v in _L)

# FLOWER ARRANGEMENT
DISC_TYPES = [
  (PINK, GOLD_CENTER, 13),
  (BABY_BLUE, GOLD_CENTER, 8),
  (PURPLE, GOLD_CENTER, 7),
  (WHITE, GOLD_CENTER, 12),
  (LIGHT_GREEN, DARK_CENTER, 9),
  (BURGUNDY, GOLD_CENTER, 6),
]

TUPLIP_COLORS= [
  PINK,
  BABY_BLUE,
  PURPLE,
  WHITE,
  LIGHT_GREEN
  BURGUNDY
]

# 3D MATHEMATICAL FUNCATIONS

# Normalize a 3d direction
def norm(v): 
     m = math.sqrt(
         v[0] ** 2 + v[1] ** 2 + v[2] ** 2) or 1.0

    return (v[0] / m, v[1] / m, v[2] / m)

# Calculate the cross product 
def cross(a, b): 
    return ( 
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0] 
    )

# Create perpendicular directions
def basis(axis):
    helper = ( 
        (0.0, 1.0, 0.0)
        if abs(axis(1)) < 0.9
        else (1.0, 0,0, 0,0) 
    )

    u = norm(cross(helper, axis)) 

    return u, cross(axis, u) 

# move a point in 3D space
def add(p, d, k): 
    return ( 
        p[0] + d[0] * k,
        p[1] + d[1] * k,
        p[2] + d[2] * k
    )

# BUILD THE FLOWER ARRAGNEMENT

def build_scene():

    # Create repeatable random positions
    rnd = random.Random(21)

    # Store the flower and stem points
     pts = []

    # Center of the bouquet
    neck = ( 0.0, -0.12, 0.0)

    C = (0.0, 0.12. 0.0) 
    D = 0.65

    # Number of flower heads 
    N = 10 

    # Golden angle
    golden = math.pi * (3 - math.sqrt(5))

    # Store flower positions
    heads = []

    # Calculate the position of each flower
    for i in  range(N): 
        el = math.radians(
           88 - 60 * math.sqrt(i / (N-1))\
        )
        az = i * golden 
        d - ( 
            math.cos(el) * math.cos(az),
            math.sin(el),
            math.cos(el) * math.sin(az) 
        )
        pos = add( 
            C, 
            d,
            D * rnd.uniform(0.92, 1.05) 
        )

        heads.append((pos, norm(d)))

    # Two flower positions will become tulips
    tulip_slots = {3, 8} 

    # Store the completed flower information
    flowers= []

    disc_i = 0

    # Assign a flower type and ccolor 
    for idx, (pos, axis) in enumerate(heads):

        base = add(pos, axis, -0.03) 

        # Create the stem 
        for j in range(70):

            t = j / 69

            p = (
                base[0] + (neck[0] - base[0]) * t,
                base[1] + (neck[1] - base[1]) * t, 
                base[2] + (neck[2] - base[2]) * t
          )

           pts.append((
               p[0], p[1], p[2], 
               azis[0], 0.0, axis[2],
             GREENS, -0.15, True, None
          ))

        # Assign two tulips
        if idx in tulip_slots: 

           n_t = lens([
               k for k in tulip_slots if k < idx 
             })

             flowers.append((
                 pos, 
                 "tulip"
               TULIP_COLORS[n_t % len(TULIP_COLORS)],
               None,
               0,
               0.11
               rnd.uniform(0, 6.28)
             ))

        # Assign the other flower types 
        else:

               petals, center, n_pet = ( 
                  DISC_TYPES[disc_i % len(DISC_TYPES)]
               )

              disc_i += 1

              flowers.append((
                  pos,
                  "disc" 
                  petals,
                  center,
                  n_pet,
                  rnd.uniforms(0.12, 0.14), 
                  rnd.uniforms(0, 6.28)\
              ))

  # Temporary return values. 
  # We'll add leaves, wrapping and decoration later
  return pts, flowers, [], []
