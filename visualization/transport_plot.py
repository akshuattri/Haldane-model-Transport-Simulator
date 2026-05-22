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

from transport.transport import transmission

os.makedirs(
    "figures",
    exist_ok=True
)

plt.style.use(
    "dark_background"
)

Ny = 20

t1 = 1.0

M = 0.1

kx = 0

H = ribbon_hamiltonian(
    Ny,
    kx,
    t1,
    M
)

energies = np.linspace(
    -4,
    4,
    400
)

Tvals = []

for E in energies:

    T = transmission(
        H,
        E
    )

    Tvals.append(T)

plt.figure(figsize=(8,5))

plt.plot(
    energies,
    Tvals,
    linewidth=2
)

plt.xlabel("Energy")
plt.ylabel("Transmission")

plt.title(
    "Quantum Transport"
)

plt.grid()

plt.tight_layout()

plt.savefig(
    "figures/transport.png",
    dpi=300
)

plt.show()
