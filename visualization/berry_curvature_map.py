import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

import numpy as np
import matplotlib.pyplot as plt

from topology.berry_curvature import berry_curvature

os.makedirs(
    "figures",
    exist_ok=True
)

plt.style.use(
    "dark_background"
)

Nk = 100

t1 = 1.0
t2 = 0.2

phi = np.pi/2

M = 0.1

kx_vals = np.linspace(
    -np.pi,
    np.pi,
    Nk
)

ky_vals = np.linspace(
    -np.pi,
    np.pi,
    Nk
)

Omega = np.zeros(
    (Nk,Nk)
)

for i,kx in enumerate(kx_vals):

    for j,ky in enumerate(ky_vals):

        Omega[j,i] = berry_curvature(
            kx,
            ky,
            t1,
            t2,
            phi,
            M
        )

plt.figure(figsize=(7,6))

plt.imshow(
    Omega,
    extent=[
        -np.pi,
        np.pi,
        -np.pi,
        np.pi
    ],
    origin="lower",
    aspect="auto"
)

plt.colorbar(
    label="Berry Curvature"
)

plt.xlabel(r"$k_x$")
plt.ylabel(r"$k_y$")

plt.title(
    "Berry Curvature Map"
)

plt.tight_layout()

plt.savefig(
    "figures/berry_curvature.png",
    dpi=300
)

plt.show()
