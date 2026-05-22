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

from hamiltonians.haldane import haldane_hamiltonian

from negf.greens_function import greens_function

os.makedirs(
    "figures",
    exist_ok=True
)

plt.style.use(
    "dark_background"
)

plt.rcParams.update({
    "font.size":14
})

t1 = 1.0
t2 = 0.2

phi = np.pi/2

M = 0.1

energies = np.linspace(
    -3,
    3,
    400
)

dos = []

kx_grid = np.linspace(
    -np.pi,
    np.pi,
    60
)

ky_grid = np.linspace(
    -np.pi,
    np.pi,
    60
)

for E in energies:

    total = 0

    for kx in kx_grid:

        for ky in ky_grid:

            H = haldane_hamiltonian(
                kx,
                ky,
                t1,
                t2,
                phi,
                M
            )

            G = greens_function(
                H,
                E
            )

            rho = -(1/np.pi)*np.imag(
                np.trace(G)
            )

            total += rho

    dos.append(total)

plt.figure(figsize=(8,5))

plt.plot(
    energies,
    dos,
    linewidth=2
)

plt.xlabel("Energy")
plt.ylabel("DOS")

plt.title(
    "Density of States"
)

plt.grid()

plt.tight_layout()

plt.savefig(
    "figures/dos.png",
    dpi=300
)

plt.show()
