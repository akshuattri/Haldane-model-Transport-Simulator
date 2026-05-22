import numpy as np

def haldane_hamiltonian(
    kx,
    ky,
    t1,
    t2,
    phi,
    M
):

    h = np.zeros(
        (2,2),
        dtype=complex
    )

    f = (
        np.exp(1j*kx)
        + 2*np.exp(-1j*kx/2)
        *np.cos(np.sqrt(3)*ky/2)
    )

    hz = (
        M
        - 2*t2*np.sin(phi)
        *(
            np.sin(np.sqrt(3)*ky)
            - 2*np.sin(np.sqrt(3)*ky/2)
            *np.cos(3*kx/2)
        )
    )

    h[0,0] = hz
    h[1,1] = -hz

    h[0,1] = t1*f
    h[1,0] = np.conj(t1*f)

    return h
