# Where the first negative eigenvalues come from

[Proof map](README.md) · [Next: the qubit receiver](receiver.md)

The useful part of a weakly entangled state can be difficult to see in a list of photon probabilities. Transposing Bob's system makes the relevant sign visible. A change to sum and difference modes then puts every negative sign in a single mode. These are tools for analyzing the state. The distant labs never interfere their beams.

## Fix the brightness

Order quadratures as $`q_A,p_A,q_B,p_B`$, with $`a=(q_A+ip_A)/\sqrt2`$ and similarly for $`b`$. Set $`[q,p]=i`$. Use the real, symmetrized covariance of a centered state. Take

```math
V=\begin{pmatrix}vI_2&cZ\\cZ&vI_2\end{pmatrix},
\quad Z=\mathrm{diag}(1,-1),\quad
v=n+\tfrac12,\quad c=n+\delta.
```

Here $`n`$ is the mean occupation of a received mode. It is held fixed and strictly positive. The state exists for $`0\le\delta\le\sqrt{n(n+1)}-n`$, since its two symplectic eigenvalues equal $`\sqrt{v^2-c^2}`$ and must be at least $`1/2`$. Equivalently, two thermal modes of variance $`\sqrt{v^2-c^2}`$ followed by two-mode squeezing of strength $`\tfrac12\,\mathrm{arctanh}(c/v)`$ produce this covariance.

At zero excess correlation the state is separable. Draw a complex amplitude $`z`$ with density $`e^{-|z|^2/n}/(\pi n)`$ and prepare $`|z\rangle|\bar z\rangle`$. This Gaussian mixture has precisely the required covariance. Each field remains noisy even as the excess vanishes.

## Signed thermal expansion

For real $`x\gt-1/2`$ define a trace-class, trace-one operator

```math
\tau_x=\frac1{1+x}\sum_{j\ge0}
\left(\frac{x}{1+x}\right)^j |j\rangle\langle j|.
```

For nonnegative $`x`$ this is the thermal state of mean $`x`$. For negative $`x`$ the weights alternate. In both cases its displacement characteristic function is $`\exp[-(x+1/2)|\alpha|^2]`$. Indeed, normal ordering the displacement gives the diagonal element $`e^{-u/2} L_j(u)`$ with $`u=|\alpha|^2`$ and $`L_j`$ the Laguerre polynomial. The generating function $`\sum_j t^j L_j(u)=e^{-ut/(1-t)}/(1-t)`$ applies since $`|x/(1+x)|\lt1`$.

Transpose in Bob's number basis flips $`p_B`$ and preserves $`q_B`$, so the off-diagonal block of the transformed covariance becomes $`cI_2`$. Let $`U`$ map the two input creation operators to $`(a^\dagger+b^\dagger)/\sqrt2`$ and $`(a^\dagger-b^\dagger)/\sqrt2`$. The two variances in this basis are $`v+c`$ and $`v-c`$. Thus

```math
\rho_\delta^\Gamma
=U(\tau_{2n+\delta}\otimes\tau_{-\delta})U^\dagger .
```

There is a trace-class subtlety in infinite dimension. Start with the trace-class right side. Its Weyl transform has the two variances just calculated. Reflecting Bob's momentum gives the characteristic function of the physical input. Equivalently, transposition exchanges Bob's two position arguments in the Hilbert–Schmidt kernel, reversing the Fourier variable conjugate to their difference. The number basis has real position wavefunctions. Uniqueness of the Weyl transform on Hilbert–Schmidt kernels proves the identity and establishes trace class here without assuming boundedness of partial transpose on trace class in general.

Since $`\delta\lt1/2`$, summing the absolute geometric weights gives $`\|\rho_\delta^\Gamma\|_1=1/(1-2\delta)`$. Hence $`\varepsilon=\delta/(1-2\delta)`$. In particular $`\delta`$ and $`\varepsilon`$ are equivalent to leading order.

## How a local channel sees the spectrum

For a physical channel on Bob's side replace each Kraus operator by its complex conjugate when acting on the transposed input. This is again a channel. It implements transposition before and after the original channel. The intertwining identity follows first on finite number cutoffs and passes to the limit since both the state and its transpose here converge in trace norm under those local cutoffs. For two product channels the output partial transpose is therefore a channel image of the input partial transpose. Hermitian trace-norm contraction gives the universal upper bound $`\mathcal N_{\rm out}\le\varepsilon`$.

Write $`V_A,V_B`$ for isometries of the resulting channels into memory and local environment. For any unit vector $`\psi`$ in the two memories, contract the memory factors to define the map

```math
T=(\langle\psi|\otimes I)(V_A\otimes V_B).
```

In the sector with $`k`$ difference photons let

```math
E_k=\mathrm{Tr}\!\left[
T U(\tau_{2n+\delta}\otimes |k\rangle\langle k|)
U^\dagger T^\dagger\right],\qquad
r=\frac{\delta}{1-\delta}.
```

Each $`E_k`$ lies in $`[0,1]`$. The tested output expectation satisfies

```math
\begin{aligned}
f_\delta&=\langle\psi|\rho_{\rm out}^\Gamma|\psi\rangle,\\
(1-\delta)f_\delta&=E_0-rE_1+H,\\
|H|&\le\sum_{k\ge2}r^k=\frac{r^2}{1-r}.
\end{aligned}
```

A negative expectation needs $`E_0=O(\delta)`$. The goal is to suppress this positive term while retaining a large response $`E_1`$ to a single photon in the difference mode.

For two qubits there is at most one negative eigenvalue. Otherwise a two-dimensional strictly negative subspace contains a product vector. To see this, identify two spanning vectors with two-by-two matrices. Their homogeneous determinant pencil has a projective zero over the complex numbers, giving a nonzero rank-one combination. But the partial transpose is nonnegative on every product vector by conjugating the second factor. Thus the largest positive value of $`-f_\delta`$, or zero if none is positive, is exactly the output negativity.

[Build the receiver](receiver.md) · [See the channel-independent bound](converse.md)
