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

from edge_states.ribbon_haldane import ribbon_hamiltonian

os.makedirs(
    "figures",
    exist_ok=True
)

plt.style.use(
    "dark_background"
)

Ny = 30

t1 = 1.0

M = 0.1

kx_vals = np.linspace(
    -np.pi,
    np.pi,
    300
)

bands = []

for kx in kx_vals:

    H = ribbon_hamiltonian(
        Ny,
        kx,
        t1,
        M
    )

    eigvals = np.linalg.eigvalsh(H)

    bands.append(eigvals)

bands = np.array(bands)

plt.figure(figsize=(8,6))

for i in range(bands.shape[1]):

    plt.plot(
        kx_vals,
        bands[:,i],
        linewidth=1
    )

plt.xlabel(r"$k_x$")
plt.ylabel("Energy")

plt.title(
    "Ribbon Edge-State Spectrum"
)

plt.grid()

plt.tight_layout()

plt.savefig(
    "figures/ribbon_edge_states.png",
    dpi=300
)

plt.show()
