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

kx_values = np.linspace(
    -np.pi,
    np.pi,
    400
)

E1 = []
E2 = []

for kx in kx_values:

    ky = 0

    H = haldane_hamiltonian(
        kx,
        ky,
        t1,
        t2,
        phi,
        M
    )

    eigvals = np.linalg.eigvalsh(H)

    E1.append(eigvals[0])
    E2.append(eigvals[1])

plt.figure(figsize=(8,5))

plt.plot(
    kx_values,
    E1,
    linewidth=2
)

plt.plot(
    kx_values,
    E2,
    linewidth=2
)

plt.xlabel(r"$k_x$")
plt.ylabel("Energy")

plt.title(
    "Haldane Model Band Structure"
)

plt.grid()

plt.tight_layout()

plt.savefig(
    "figures/band_structure.png",
    dpi=300
)

plt.show()
