# Canceling thermal noise one photon number at a time

[Proof map](README.md) · [Signed spectrum](spectrum.md) · [Next: the upper bound](converse.md)

At the separable boundary the transposed input is a mixture of identical coherent states on the two sides. If each local device maps a coherent state to the same pure qubit, the two qubits have no singlet component. This suggests making the map behave that way for the photon numbers most likely to occur. The response to a difference between the fields must survive.

## A finite set of rotations

Fix an integer $`K\ge1`$. At both labs start the qubit in its ground state, with the qubit transition resonant with the oscillator. Set $`p_0=0`$ and

```math
p_k=\begin{cases}
(k/K)(1-p_{k-1}) & 1\le k\le K,\\
0 & k\gt K.
\end{cases}
```

Induction gives $`0\le p_k\le1`$. In each addressed sector rotate by angle $`\arcsin\sqrt{p_k}`$ to implement the isometry

```math
V|k\rangle=\sqrt{1-p_k}\,|0,k\rangle
+\sqrt{p_k}\,|1,k-1\rangle .
```

The second term is absent at zero. The labels are qubit and residual oscillator. Each image has norm one and distinct inputs have distinct total excitation. The orthogonal partner in each doublet completes a real rotation. Trace out the oscillator. Because the entries are real, the same isometry works on Bob's side in the transposed calculation.

This costs one initially pure qubit, one local mode and $`K`$ specified doublet rotations per lab. The rotation angles require number selectivity. This is an ideal control model, with no estimate of pulse duration, control error or synthesis cost.

## Why the recurrence works

Use the entire unnormalized coherent vector $`|z))=\sum_{k\ge0} z^k|k\rangle/\sqrt{k!}`$. Split $`V|z))`$ into environment components $`A(z)`$ for ground and $`B(z)`$ for excited. At environment number $`j`$ their coefficients are

```math
A_j(z)=\sqrt{1-p_j}\,\frac{z^j}{\sqrt{j!}},
\qquad
B_j(z)=\sqrt{p_{j+1}}\,\frac{z^{j+1}}{\sqrt{(j+1)!}}.
```

Requiring $`B_j(z)=(z/\sqrt K)A_j(z)`$ for $`0\le j\lt K`$ gives exactly the recurrence. Hence $`B(z)-(z/\sqrt K)A(z)`$ has no powers through degree $`K`$.

Test with the singlet $`\psi_-=(|10\rangle-|01\rangle)/\sqrt2`$. The environment vector after contracting the two outputs is

```math
\frac{B(z)\otimes A(z)-A(z)\otimes B(z)}{\sqrt2}.
```

All terms through degree $`K`$ vanish. The input $`|z))\otimes|z))`$ is the image under $`U`$ of $`|\sqrt2 z))\otimes|0\rangle`$. Comparing coefficients proves $`TU|j,0\rangle=0`$ for every $`j\le K`$. This is cancellation of amplitudes before the environments are discarded.

## A finite bound

Use $`E_k,r`$ from the [signed expansion](spectrum.md). The only remaining positive contribution in sector zero comes from the geometric tail. Put

```math
q=\frac{2n+\delta}{1+2n+\delta}.
```

Then $`E_0\le q^{K+1}`$. In sector one, retain just the collective vacuum term of weight $`1-q`$. The input $`U|0,1\rangle`$ is the antisymmetric one-photon state. With probability $`p_1=1/K`$ it transfers to the singlet with both environments in vacuum. Consequently $`E_1\ge(1-q)/K`$, and

```math
(1-\delta)\mathcal N_{\rm out}
\ge \frac{r(1-q)}{K}-q^{K+1}-\frac{r^2}{1-r}.
```

Choose

```math
K=\left\lceil\frac{2\log(1/\delta)}{\log(1/q)}\right\rceil .
```

Now $`q^{K+1}\le\delta^2`$. For fixed $`n\gt0`$ the gain is of order $`\delta/\log(1/\delta)`$ and both subtractions are $`O_n(\delta^2)`$. This gives the claimed lower bound. The finite inequality can be conservative. For $`n=1/2`$, $`\delta=0.01`$ and $`K=14`$ it guarantees more than 0.000225. The [direct result](../verification/README.md) is about 0.000669.

## Why matching the first rotation is insufficient

For any such real rotation family, the singlet probability on $`U|2,0\rangle`$ equals

```math
\frac14\left(\sqrt{p_2}-\sqrt{2p_1(1-p_1)}\right)^2.
```

To derive it, expand the input in $`|20\rangle,|11\rangle,|02\rangle`$ with amplitudes $`1/2,1/\sqrt2,1/2`$. The two residual one-photon locations give equal squared mismatches. Thus even a small error at the second step enters $`E_0`$ with weight $`(1-q)q^2`$, which stays positive at fixed brightness. A mismatch of order $`K^{-3/2}`$ in amplitude would leave a term of order $`K^{-3}`$, larger than $`\delta`$ for logarithmic $`K`$. This explains why control of the positive sector matters.

[Why no other qubit receiver can remove the logarithm](converse.md)
