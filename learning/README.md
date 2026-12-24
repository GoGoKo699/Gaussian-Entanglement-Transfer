# From squeezed light to a memory with two levels

[Overview](../README.md) · [30 milestones](milestones.md) · [Exact statements](../science/README.md)

Imagine trying to preserve just the coherence between zero and one photon. When two or more photons arrive, you have to do something with them. If your memory has only two levels, either label you choose can already occur in a useful trial. A third label gives those events somewhere separate to go. The surprising point is that even a coherent, carefully tuned two-level receiver pays a price.

## Start with one review

Use Christian Weedbrook and coauthors, [*Gaussian Quantum Information*, arXiv:1110.3234v1](https://arxiv.org/abs/1110.3234v1). The page links below refer to the [51-page version](https://arxiv.org/pdf/1110.3234v1). Section numbers are the most reliable landmarks.

| Read | Take from it | Use it here |
|---|---|---|
| [II.A.1, pp. 5–6](https://arxiv.org/pdf/1110.3234v1#page=5) | A Gaussian state is specified by its first and second moments. | Fix the marginal brightness and tune the pair correlation. |
| [II.B.1–2, pp. 6–7](https://arxiv.org/pdf/1110.3234v1#page=6) | Thermal weights are geometric. Coherent states overlap at every finite separation. | One fact pays for a cutoff, the other restricts local qubit directions. |
| [II.B.6–7, p. 8](https://arxiv.org/pdf/1110.3234v1#page=8) | A balanced beam splitter rotates modes. Two-mode squeezing produces pair correlations. | Prepare the optical example, then change coordinates to analyze it. |
| [II.C.3 and II.D.1–2, pp. 9–11](https://arxiv.org/pdf/1110.3234v1#page=9) | Partial transpose reverses one momentum. Its symplectic spectrum detects the boundary here. | Identify the signed difference mode and translate the entanglement measure. |

## Translate the conventions

The review assigns unit variance to vacuum. Here the vacuum variance is $`1/2`$. Divide each of its quadratures by $`\sqrt2`$ and each covariance entry by two. The annihilation operator and photon number stay unchanged. Our $`n`$ is the photon number **after** squeezing. The thermal occupation before squeezing is $`\sqrt{(n+1/2)^2-c^2}-1/2`$ for correlation $`c=n+\delta`$.

The review's Eq. (61) takes a logarithm of the trace norm. We use the ordinary negativity. In either convention the trace norm itself is $`1+2\mathcal N`$. For example, at $`n=1/2`$ and $`c=0.51`$ the partially transposed difference variance here is $`1-0.51=0.49`$. In the review's units it is 0.98. The trace norm is $`1/0.98`$ and the negativity is $`1/98`$.

## The step beyond covariance matrices

The review tells us how much entanglement the beams carry. The receivers can be non-Gaussian, so their entire action cannot be inferred from how they change a covariance matrix. The [signed expansion](../science/spectrum.md) retains the photon eigenvectors too.

Try comparing two single-photon inputs. A photon in the sum mode gives equal amplitudes at the two labs. The singlet subtracts them and gives zero. A photon in the difference mode gives opposite amplitudes. The singlet adds their magnitudes instead. The [receiver](../science/receiver.md) makes this cancellation persist when extra sum-mode photons are present.

The [upper bound](../science/converse.md) reverses the question. If a device suppresses equal inputs very well, how sensitive can it remain to a small difference? Two qubit facts matter. Almost zero weight in one direction means that almost all weight lies in the other. Also, the directions of a pure qubit form a sphere, with perpendicular states at opposite points. Analyticity limits how quickly the direction can turn while avoiding every opposite pair.

For a concrete check, compare the [calculation at two cutoffs](../verification/README.md) with the [three-level output](../science/flag.md). The cutoffs in that calculation approximate the input oscillator. The number of programmed rotations is part of the receiver. The dimension in the theorem counts only the retained levels.
