import numpy as np

from hamiltonians.haldane import haldane_hamiltonian

def berry_curvature(
    kx,
    ky,
    t1,
    t2,
    phi,
    M,
    dk=1e-3
):

    H = haldane_hamiltonian(
        kx,
        ky,
        t1,
        t2,
        phi,
        M
    )

    Hkx = (
        haldane_hamiltonian(
            kx + dk,
            ky,
            t1,
            t2,
            phi,
            M
        ) - H
    ) / dk

    Hky = (
        haldane_hamiltonian(
            kx,
            ky + dk,
            t1,
            t2,
            phi,
            M
        ) - H
    ) / dk

    eigvals, eigvecs = np.linalg.eigh(H)

    omega = 0

    n = 0

    for m in range(1,2):

        vn = eigvecs[:,n]
        vm = eigvecs[:,m]

        term1 = np.vdot(
            vn,
            Hkx @ vm
        )

        term2 = np.vdot(
            vm,
            Hky @ vn
        )

        term3 = np.vdot(
            vn,
            Hky @ vm
        )

        term4 = np.vdot(
            vm,
            Hkx @ vn
        )

        omega += 1j * (
            term1*term2
            - term3*term4
        ) / (
            eigvals[n]
            - eigvals[m]
        )**2

    return np.real(omega)
