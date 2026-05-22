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

from negf.greens_function import greens_function

def transmission(
    H,
    E,
    gamma=0.5
):

    dim = H.shape[0]

    SigmaL = np.zeros(
        (dim,dim),
        dtype=complex
    )

    SigmaR = np.zeros(
        (dim,dim),
        dtype=complex
    )

    SigmaL[0,0] = -1j*gamma

    SigmaR[-1,-1] = -1j*gamma

    G = greens_function(
        H,
        E
    )

    GammaL = 1j*(
        SigmaL
        - SigmaL.conj().T
    )

    GammaR = 1j*(
        SigmaR
        - SigmaR.conj().T
    )

    T = np.real(
        np.trace(
            GammaL
            @ G
            @ GammaR
            @ G.conj().T
        )
    )

    return T
