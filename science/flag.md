# A third level keeps failures separate

[Proof map](README.md) · [Two-level limit](converse.md) · [Reproduce the example](../verification/README.md)

## A deterministic three-level output

Each lab uses the Kraus operators

```math
F=|0\rangle\langle0|+|1\rangle\langle1|,
\qquad
F_j=|2\rangle\langle j| \quad (j\ge2).
```

Here the bras are oscillator levels and the kets are memory levels. Completeness is immediate. Coherence between zero and one photon survives. Coherence between that sector and the higher occupations is erased. An ideal binary measurement of membership in the first two levels followed by a local transfer or flag suffices.

The output is block diagonal in the two success labels. Any block containing a flag is a product of that fixed flag with a state on the other side, up to normalization. Partial transpose preserves these blocks. All negative eigenvalues must therefore come from the unnormalized two-qubit block.

The vector $`\psi_-=(|10\rangle-|01\rangle)/\sqrt2`$ is $`U|0,1\rangle`$ in the [signed spectrum](spectrum.md). It lies entirely inside the retained block and has eigenvalue

```math
-\frac{1}{1+2n+\delta}\,\frac{\delta}{(1-\delta)^2}.
```

The real local projection commutes with partial transpose, so this eigenvalue survives unchanged. The two-qubit block has at most one negative eigenvalue. Thus

```math
\mathcal N_{\rm flag}
=\frac{\delta}{(1+2n+\delta)(1-\delta)^2},
\qquad
\frac{\mathcal N_{\rm flag}}{\varepsilon}
\longrightarrow \frac{1}{1+2n}.
```

This is the negativity per unconditional output. Dividing by the probability of two successes would describe a different experiment. The upper bound by input negativity proves the linear order for all equal local dimensions of at least three. Higher-dimensional memories can leave the remaining levels unused.

## What classical communication can replace

Let each lab perform the same binary measurement and send its outcome to the other. On joint success retain the projected qubits. On any failure both labs prepare ground-state qubits. Erase the measurement records. The extra positive term in the output is proportional to $`|00\rangle\langle00|`$, orthogonal to the negative eigenvector even after partial transpose. Hence the same negative eigenvalue survives and gives exactly the flagged negativity. This is a deterministic protocol with one transmitted bit per party.

For the matching order upper bound, partial transposition conjugates Bob's local Kraus operators in every classical branch. The conjugated branches remain a trace-preserving operation together, by the local completeness relations. Trace-norm contraction again applies. This comparison leaves the performance of one-way communication open.

## Why the path to the boundary matters

Let a pure squeezed vacuum have amplitudes $`\sqrt{1-t^2}\,t^j`$ on $`|j,j\rangle`$ with $`t\to0^+`$. Its input negativity is $`t/(1-t)`$ by summing pairwise products of Schmidt coefficients. Now the photon numbers agree exactly. Each side transfers the first two levels coherently and sends every higher input incoherently to qubit ground. Both projections always agree without sending a message.

The only transferred off-diagonal pair is between $`|00\rangle`$ and $`|11\rangle`$, with entry $`(1-t^2)t`$. There is no population on $`|01\rangle`$ or $`|10\rangle`$. The output negativity equals that entry, so the retained fraction tends to one. Here $`n=t^2/(1-t^2)`$ vanishes. At fixed positive brightness, in contrast, the separable boundary still contains the full distribution of coherent amplitudes that drives the [upper bound](converse.md).

The results compare equal output dimensions for one pair and measure ordinary negativity. The flag example gives a sufficient resource. It does not settle the optimum for asymmetric output dimensions, collective processing of many pairs or finite-precision control.
