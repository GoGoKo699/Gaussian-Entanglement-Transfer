# A dimension threshold for local transfer

[Overview](../README.md) · [Background](../learning/README.md) · [Literature](../references/README.md)

A weak source presents two different problems. A receiver has to capture a small coherence, and it has to keep ordinary thermal fluctuations from masking that coherence. Even perfectly synchronized receivers face the second problem. A memory with room for a local failure flag can isolate the useful part of every shot.

## The theorem

Let $`\rho_\delta`$ be the centered Gaussian state of modes $`a,b`$ with fixed mean occupation $`n\gt0`$ on each side, $`\langle ab\rangle=n+\delta`$ real, and vanishing $`\langle a^2\rangle,\langle b^2\rangle,\langle a^\dagger b\rangle`$. Take $`\delta\to0^+`$ within the physical interval. Write $`\Gamma`$ for partial transpose on the second system and use the ordinary negativity

```math
\mathcal N(\rho)=\frac{\|\rho^\Gamma\|_1-1}{2},
\qquad
\varepsilon=\mathcal N(\rho_\delta)
=\frac{\delta}{1-2\delta}.
```

Let $`M_d`$ be the supremum of the output negativity over two independent trace-preserving quantum channels, each taking its one oscillator to a memory of dimension $`d`$. Channels can depend on $`n,\delta`$ and have arbitrary local environments. There is no communication, shared entangled ancilla or conditioning on success. All local information outside the memories is discarded. Shared classical randomness cannot improve a supremum of this convex objective.

**Theorem.** For each fixed positive $`n`$, as the input negativity decreases to zero,

```math
\begin{aligned}
M_2&=\Theta_n\!\left(\frac{\varepsilon}{\log(1/\varepsilon)}\right),\\
M_d&=\Theta_n(\varepsilon)\qquad (d\ge3).
\end{aligned}
```

Here the two-sided constants and the onset of the asymptotic regime may depend on $`n`$. All logarithms are natural. Qubits with one simultaneous classical bit sent by each party can also achieve linear scaling. No claim of an optimal leading constant or a minimum number of messages is needed.

## Proof route

1. [The optical source and the signed spectrum](spectrum.md). After partial transposition a change of modes separates a positive collective excitation from a signed difference mode. The leading positive contribution tests two identical coherent amplitudes. The leading negative one tests their relative variation.
2. [A receiver with two levels](receiver.md). Make the positive contribution vanish through a chosen photon number using a recurrence. The remaining thermal tail falls exponentially. The useful response falls only inversely with the cutoff.
3. [An upper bound for every local qubit channel](converse.md). Small positive contribution forces an almost pure output over an expanding disk, except for a separate class of test vectors controlled directly by positivity. Analyticity then limits the response to a change in relative amplitude.
4. [What the flag changes](flag.md). Compute the exact entanglement of the unconditional flagged output, exhibit a classical alternative, and change the path to the boundary to test the fixed-brightness hypothesis.

The [finite checks](../verification/README.md) use a separate physical reconstruction of the input and an exact calculation with photon matrix elements. The upper bound is analytic.
