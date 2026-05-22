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

from nonhermitian.nonhermitian_haldane import nonhermitian_haldane

os.makedirs(
    "figures",
    exist_ok=True
)

plt.style.use(
    "dark_background"
)

t1 = 1.0
t2 = 0.2

phi = np.pi/2

M = 0.1

gamma = 0.5

eig_real = []
eig_imag = []

kx_vals = np.linspace(
    -np.pi,
    np.pi,
    100
)

for kx in kx_vals:

    ky = 0

    H = nonhermitian_haldane(
        kx,
        ky,
        t1,
        t2,
        phi,
        M,
        gamma
    )

    eigvals = np.linalg.eigvals(H)

    for val in eigvals:

        eig_real.append(
            np.real(val)
        )

        eig_imag.append(
            np.imag(val)
        )

plt.figure(figsize=(7,7))

plt.scatter(
    eig_real,
    eig_imag,
    s=20
)

plt.xlabel("Re(E)")
plt.ylabel("Im(E)")

plt.title(
    "Non-Hermitian Haldane Spectrum"
)

plt.grid()

plt.tight_layout()

plt.savefig(
    "figures/nonhermitian_spectrum.png",
    dpi=300
)

plt.show()
