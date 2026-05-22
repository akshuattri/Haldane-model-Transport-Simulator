import numpy as np

def greens_function(
    H,
    E,
    eta=1e-5
):

    dim = H.shape[0]

    I = np.eye(dim)

    G = np.linalg.inv(
        (E + 1j*eta)*I - H
    )

    return G
