"""Exact finite checks for the transfer channels. Only the display uses floats."""

from fractions import Fraction as F
from math import comb


def probabilities(K):
    """Include p[K+1] = 0 so the first level beyond the ramp can be tested."""
    p = [F(0)]
    for k in range(1, K + 1):
        p.append(F(k, K) * (1 - p[-1]))
    return p + [F(0)]


def leakage(j, p):
    """Squared singlet projection of the balanced |j,0> input, j <= K+1."""
    total = F(0)
    for m in range(j):
        # After discarding (m, h), the |01> and |10> amplitudes are
        # nonnegative. Their squares include the singlet factor 1/2.
        h = j - 1 - m
        left = F(comb(j, m), 2**(j + 1)) * (1 - p[m]) * p[h + 1]
        right = F(comb(j, m + 1), 2**(j + 1)) * p[m + 1] * (1 - p[h])
        if left != right:
            # Only the two edge labels at j = K+1 can be unmatched.
            assert j == len(p) - 1 and min(m, h) == 0 and left * right == 0
            total += left + right
    return total


def physical_scores(n, delta, K, p):
    """Return minus the PT singlet expectation for the qubit and flag outputs."""
    c = n + delta
    D = (1 + n)**2 - c**2
    A, B = c / D, 1 - (1 + n) / D

    def fock(i, j):
        """Return rho[ij,ij] and rho[ij,i+1 j+1] / sqrt((i+1)(j+1))."""
        terms = [
            comb(i, t) * comb(j, t) * A**(2 * t) * B**(i + j - 2 * t) / D
            for t in range(min(i, j) + 1)
        ]
        return sum(terms), A * sum(w / (t + 1) for t, w in enumerate(terms))

    # The exact thermal marginal includes every partner level, even j > K.
    single = sum(p[i] * (n / (1 + n))**i / (1 + n) for i in range(1, K + 1))
    both = coherence = F(0)
    for i in range(K + 1):
        for j in range(K + 1):
            pop, pair = fock(i, j)
            both += p[i] * p[j] * pop
            if i < K and j < K:
                # Substitute p[i+1] and p[j+1] to cancel both square roots.
                coherence += pair * (i + 1) * (j + 1) * (1 - p[i]) * (1 - p[j]) / K
    flag = fock(0, 0)[1] - fock(0, 1)[0]
    return coherence - (single - both), flag


def lower_bound(n, delta, K):
    q = (2 * n + delta) / (1 + 2 * n + delta)
    r = delta / (1 - delta)
    return (r / K / (1 + 2 * n + delta) - q**(K + 1) - r**2 / (1 - r)) / (1 - delta)


def test_transfer():
    n = F(1, 2)
    for delta, K in [(F(0), 14), (F(1, 100), 14), (F(1, 10000), 27)]:
        p = probabilities(K)
        assert all(0 <= x <= 1 for x in p)
        assert all(leakage(j, p) == 0 for j in range(K + 1))
        edge = leakage(K + 1, p)
        assert edge == (K + 1) * p[1] * (1 - p[K]) / 2**(K + 1) > 0

        score, flag = physical_scores(n, delta, K, p)
        bound = lower_bound(n, delta, K)
        assert flag == delta / ((1 + 2 * n + delta) * (1 - delta)**2)
        assert bound <= score <= flag  # Comparison at these parameter points.
        if delta:
            assert bound > 0 and score > 0
        else:
            assert score <= 0 and flag == 0
        print(f"delta={delta} K={K}  -PT singlet={float(score):.12g}  "
              f"bound={float(bound):.12g}  flag={float(flag):.12g}  "
              f"leakage(K+1)={float(edge):.12g}")


if __name__ == "__main__":
    test_transfer()
