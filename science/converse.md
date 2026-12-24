# Why every two-level receiver loses a logarithm

[Proof map](README.md) · [Signed spectrum](spectrum.md) · [Next: the third level](flag.md)

The labs may design different devices. They can retune both devices as the state approaches separability and use arbitrarily large environments. The proof below gives constants independent of all those choices.

## The test that needs to be small

Fix $`n\gt0`$, a small positive $`\delta`$, two channels and a normalized two-qubit vector $`\psi`$ with negative partial-transpose expectation $`f_\delta`$. Use the [signed expansion](spectrum.md), including the conjugated channel on Bob's side. Write $`A(z)=V_A|z\rangle`$ and $`B(z)=V_B|z\rangle`$ for normalized coherent inputs. Put $`m=n+\delta/2`$ and let $`\mu_m`$ be the complex Gaussian probability with density $`e^{-|z|^2/m}/(\pi m)`$.

The collective thermal mode is a mixture of coherent states of amplitude $`\sqrt2 z`$ with this law. Angular integration removes off-diagonal terms and radial integration gives the geometric weights. The balanced change of modes gives

```math
E_0=\int\|T|z,z\rangle\|^2\,d\mu_m(z)=O(\delta).
```

For the next sector, replace the difference vacuum by one photon. Writing $`D(z)`$ for displacement and $`|1_z\rangle=D(z)|1\rangle`$, one gets

```math
E_1=\frac12\int
\left\|T\big(|1_z,z\rangle-|z,1_z\rangle\big)\right\|^2
d\mu_m(z).
```

Here $`|1_z,z\rangle`$ means $`|1_z\rangle\otimes|z\rangle`$. These identities follow because the collective displacement becomes the same displacement on both modes. We will show why a small response to equal inputs suppresses sensitivity to their difference.

## From a Gaussian average to an entire disk

Let $`w_j=(1-q)q^j`$ with $`q=2m/(1+2m)`$. In the coherent expansion of $`|z,z\rangle`$ on $`U|j,0\rangle`$ the coefficients are $`a_j=e^{-|z|^2}(\sqrt2 z)^j/\sqrt{j!}`$. Cauchy–Schwarz with these weights gives

```math
\begin{aligned}
\|T|z,z\rangle\|^2
&\le E_0\sum_{j\ge0}|a_j|^2/w_j\\
&=(1+2m) E_0\,e^{|z|^2/m}.
\end{aligned}
```

Choose $`R^2=c_n\log(1/\delta)`$, for instance $`c_n=1/(10+2/n)`$. On $`|z|\le R`$ the tested norm is at most

```math
\eta=\sqrt{(1+2m)E_0}\,e^{R^2/(2m)}.
```

Then $`R^4e^{5R^2/2}\eta=o(1)`$. Indeed the power of $`\delta`$ in this bound is at least $`1/2-c_n(5+1/n)/2=1/4`$, up to a logarithmic factor. All subsequent estimates apply for sufficiently small $`\delta`$ depending only on $`n`$.

Let $`\beta`$ be the smaller Schmidt amplitude of $`\psi`$. Two cases are needed. We first handle the case where the test has enough support on both local qubit directions.

## Case one, a test with two appreciable Schmidt amplitudes

Suppose $`\beta\ge R^{-4}`$. Let $`\sigma_A(z),\sigma_B(z)`$ denote the reduced qubits. If $`\lambda`$ is the smaller eigenvalue of $`\sigma_A(z)`$, then

```math
\begin{aligned}
\eta^2&\ge\langle\psi|\sigma_A(z)\otimes\sigma_B(z)|\psi\rangle\\
&\ge\lambda\langle\psi|I\otimes\sigma_B(z)|\psi\rangle
\ge\lambda\beta^2 .
\end{aligned}
```

The last step uses that the smaller eigenvalue of either marginal of $`\psi`$ is $`\beta^2`$. The same argument holds for Bob. By Schmidt decomposition there are unit vectors $`u_z,e_z`$ with

```math
\|A(z)-u_z\otimes e_z\|\le d,
\qquad d=\sqrt2\,\eta/\beta .
```

We use only this uniform estimate. The factors need no continuous choice of phase.

### A holomorphic qubit direction

Project the environment onto the fixed vector $`e_0`$ at the center. Define

```math
g(z)=(I\otimes\langle e_0|)V_A
\sum_{j\ge0}\frac{z^j}{\sqrt{j!}}|j\rangle .
```

This vector is entire by local norm convergence. Its normalized-input counterpart $`e^{-|z|^2/2}g(z)`$ has norm at least $`e^{-R^2/2}-d`$. Indeed its component along $`u_0`$ differs from $`\langle A(0)|A(z)\rangle=e^{-|z|^2/2}`$ by at most $`d`$. Its component perpendicular to $`u_z`$ has norm at most $`d`$. Thus the ray $`[g(z)]`$ is holomorphic throughout the disk and differs from $`[u_z]`$ by $`O(de^{R^2/2})`$ in distance between rank-one projectors.

No two of these holomorphic rays are orthogonal. The coherent overlap and the product estimate give

```math
|\langle u_z|u_w\rangle|
\ge e^{-|z-w|^2/2}-2d\ge e^{-2R^2}-2d .
```

Changing the rays to those of $`g`$ perturbs the absolute overlap by at most $`O(de^{R^2/2})`$, after aligning phases. This is $`o(e^{-2R^2})`$ by the choice of radius.

### Why analyticity limits the variation

A holomorphic disk map into the qubit sphere whose image contains no pair of orthogonal rays has spherical derivative $`O(1/R)`$ on the concentric half-disk. Here is the uniformity argument. From each of the Pauli $`X,Y,Z`$ eigenbases, at least one ray is omitted. This gives one of eight fixed triples of distinct omitted rays. Rescale the disk to unit radius. For each triple, Montel's theorem makes the family normal and Marty's criterion bounds its spherical derivatives on the closed half-disk. Taking the largest of eight bounds and undoing the rescaling proves the assertion. See the [complex analysis sources](../references/README.md).

On any unit disk centered at $`|z|\le R/3`$, the projected directions therefore stay within $`O(1/R)`$ of $`[u_z]`$. The same is true for the original qubit factors by the approximation above. With $`P_z=I-|u_z\rangle\langle u_z|`$, this yields

```math
\sup_{|h|\le1}\|(P_z\otimes I)A(z+h)\|=O(1/R).
```

### One displaced excitation

To differentiate, use an entire vector in the displaced coordinate. The normalized coherent vector itself depends on the complex conjugate of its argument. Set

```math
G_z(h)=(P_z\otimes I)V_A D(z)
\sum_{j\ge0}\frac{h^j}{\sqrt{j!}}|j\rangle .
```

By the displacement law its norm on the unit circle is at most $`e^{1/2}`$ times the preceding bound. The vector Cauchy estimate at zero gives

```math
\|(P_z\otimes I)V_A|1_z\rangle\|
=\|G_z'(0)\|=O(1/R).
```

The parallel part is $`u_z\otimes e'`$ with $`\|e'\|\le1`$. Contracting $`u_z\otimes e_z`$ and $`B(z)`$ with $`\langle\psi|`$ has norm at most $`\eta+d`$ by the diagonal estimate. Replacing the unit environment vector $`e_z`$ by $`e'`$ cannot increase this norm, since it factors out of the contraction. The perpendicular part contributes $`O(1/R)`$. Hence $`\|T|1_z,z\rangle\|=O(1/R)`$. Apply the same reasoning to Bob to bound the other term.

The tail outside $`R/3`$ has probability $`e^{-R^2/(9m)}`$ and the squared response to a normalized state is at most one. Consequently $`E_1=O_n(R^{-2})`$. Dropping the nonnegative $`E_0`$ in the signed expansion gives $`-f_\delta=O_n(\delta/R^2)`$.

## Case two, a nearly product test

Suppose $`\beta\lt R^{-4}`$. A test vector close to a product vector gives a weak purity estimate. Instead freeze the chosen channels and vector and vary the physical source parameter from zero to $`h_0`$, where

```math
0\lt h_0\lt\min\{1/2,\sqrt{n(n+1)}-n\}.
```

Write $`f(h)`$ for the resulting expectation, so $`f(\delta)=f_\delta`$. Its first two derivatives are uniformly bounded in the channels and test vector. In the signed spectrum the two thermal ratios stay in absolute value below some $`s_0\lt1`$. Differentiating their geometric weights up to twice yields summable majorants bounded by a constant times $`(1+j)^2s_0^{\max(0,j-2)}`$ per mode. Thus the input transpose has bounded trace-norm derivatives. The isometries and the test contract these estimates.

At zero the output is separable, so $`0\le f(0)\le C_n\delta`$ by the derivative bound and negativity at $`\delta`$. For every physical $`h`$ the smallest eigenvalue of $`(|\psi\rangle\langle\psi|)^\Gamma`$ is $`-\beta\sqrt{1-\beta^2}`$. Testing it against the physical output gives $`f(h)\ge-\beta`$.

Take $`s=R^{-2}`$, so $`s\le h_0`$ eventually and $`\beta\lt s^2`$. Taylor's formula at zero evaluated at $`s`$ gives

```math
f'(0)\ge-\frac{\beta+C_n\delta}{s}-C_n s
\ge -C'_n s .
```

We used $`\delta=o(s^2)`$. A second evaluation at $`\delta`$ now gives $`f_\delta\ge-C''_n\delta s`$. This argument freezes a different pair of channels at each target $`\delta`$. It never differentiates a family of optimized devices.

## Conclusion

Both cases yield the same bound for every negative test. A two-qubit partial transpose has at most one negative eigenvalue, so taking the supremum over devices proves

```math
M_2=O_n\!\left(\frac{\delta}{\log(1/\delta)}\right).
```

The [rotations](receiver.md) attain this order. The two-level assumption enters at several points. In particular, a small minimum eigenvalue forces a qubit close to pure, whereas a three-dimensional state can still have two substantial eigenvalues. The [flag channel](flag.md) exploits exactly this extra direction.
