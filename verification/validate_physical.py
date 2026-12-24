"""Independent Fock-space check for n = 1/2, K = 14. Run with Python 3.

Recover both occupations and the signed pair moment, preserve
trace and positivity, and check stability at two cutoffs. Both negativities
should vanish at the separable boundary and be positive at delta = 0.01.

Exponentiating the truncated squeezing generator changes the upper levels.
Cutoff agreement provides an empirical convergence check.
No projection onto a successful event or trace renormalization is used.
"""

import numpy as np
from scipy.linalg import expm


ATOL = 1e-11


def squeezed_thermal(n, c, dim):
    """Apply exp[r(a†b† − ab)] to a product of identical thermal states."""
    v = n + 0.5
    nu = np.sqrt(v**2 - c**2)
    q = (nu - 0.5) / (nu + 0.5)  # Thermal population ratio.
    r = np.arctanh(c / v) / 2
    rho = np.zeros((dim**2, dim**2))
    # Pair creation keeps the photon-number difference fixed. Exchange
    # symmetry gives the second block for the opposite difference.
    for d in range(dim):
        k = np.arange(dim - d)
        raise_pair = np.diag(np.sqrt(k[1:] * (k[1:] + d)), -1)
        squeeze = expm(r * (raise_pair - raise_pair.T))
        weights = (1 - q)**2 * q**(2 * k + d)
        block = (squeeze * weights) @ squeeze.T
        indices = (k + d) * dim + k
        rho[np.ix_(indices, indices)] = block
        if d:
            indices = k * dim + k + d
            rho[np.ix_(indices, indices)] = block
    return rho.reshape((dim,) * 4)


def devices(dim, K):
    """Kraus tensors indexed by discarded level, output, input."""
    if not 1 <= K < dim:
        raise ValueError("The cutoff must include level K >= 1.")
    p = np.zeros(dim)
    for k in range(1, K + 1):
        p[k] = (k / K) * (1 - p[k - 1])
    qubit = np.zeros((dim, 2, dim))
    qubit[:, 0] = np.diag(np.sqrt(1 - p))
    qubit[:, 1] = np.diag(np.sqrt(p[1:]), 1)

    flag = np.zeros((dim - 1, 3, dim))
    flag[0, 0, 0] = flag[0, 1, 1] = 1
    for k in range(2, dim):
        flag[k - 1, 2, k] = 1
    return qubit, flag


def output_negativity(rho, kraus):
    """Apply independent local channels and transpose Bob's output indices."""
    channel = np.einsum("uai,ubj->abij", kraus, kraus.conj())
    out = np.einsum("abij,ikjl,cdkl->acbd", channel, rho, channel, optimize=True)
    size = kraus.shape[1]**2
    matrix = out.reshape(size, size)
    np.testing.assert_allclose(matrix, matrix.conj().T, atol=ATOL, rtol=0)
    np.testing.assert_allclose(matrix.trace(), 1, atol=ATOL, rtol=0)
    assert np.linalg.eigvalsh(matrix).min() >= -ATOL
    pt = out.swapaxes(1, 3).reshape(size, size)
    return np.maximum(-np.linalg.eigvalsh(pt), 0).sum()


def physical_negativities(delta, dim):
    """Return the qubit and flag negativities in that order."""
    n = 0.5
    c = n + delta
    rho = squeezed_thermal(n, c, dim)
    k = np.arange(dim)
    a = np.diag(np.sqrt(k[1:]), 1)
    moments = (np.einsum("ijij,i->", rho, k), np.einsum("ijij,j->", rho, k),
               np.einsum("ijkl,ki,lj->", rho, a, a))
    np.testing.assert_allclose(moments, (n, n, c), atol=ATOL, rtol=0)
    return np.array([output_negativity(rho, ops) for ops in devices(dim, 14)])


def test_physical():
    """Compare independent cutoffs against the physical simulation baseline."""
    for delta, expected in [(0.0, (0, 0)),
                            (0.01, (0.00066850513797356, 0.0050761395552591))]:
        low = physical_negativities(delta, 28)
        high = physical_negativities(delta, 36)
        np.testing.assert_allclose(low, high, atol=ATOL, rtol=0)
        np.testing.assert_allclose(high, expected, atol=ATOL, rtol=0)
        print(f"delta={delta:.2f}  qubit={high[0]:.13g}  flag={high[1]:.13g}")


if __name__ == "__main__":
    test_physical()
