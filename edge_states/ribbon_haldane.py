import numpy as np

def ribbon_hamiltonian(
    Ny,
    kx,
    t1,
    M
):

    dim = 2*Ny

    H = np.zeros(
        (dim,dim),
        dtype=complex
    )

    for y in range(Ny):

        a = 2*y
        b = 2*y + 1

        H[a,b] = (
            t1*(1 + np.exp(-1j*kx))
        )

        H[b,a] = np.conj(
            H[a,b]
        )

        H[a,a] = M
        H[b,b] = -M

        if y < Ny-1:

            H[b,a+2] = t1
            H[a+2,b] = t1

    return H
