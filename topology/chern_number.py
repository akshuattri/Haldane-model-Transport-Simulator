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

from topology.berry_curvature import berry_curvature

def compute_chern_number():

    t1 = 1.0
    t2 = 0.2

    phi = np.pi/2

    M = 0.1

    Nk = 60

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

    total = 0

    dk = 2*np.pi/Nk

    for kx in kx_vals:

        for ky in ky_vals:

            omega = berry_curvature(
                kx,
                ky,
                t1,
                t2,
                phi,
                M
            )

            total += omega * dk * dk

    chern = total / (2*np.pi)

    print(
        "Chern Number:",
        np.round(chern,3)
    )

if __name__ == "__main__":

    compute_chern_number()
