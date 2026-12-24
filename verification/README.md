# Reproducing the transfer checks

[Proof map](../science/README.md) · [Receiver](../science/receiver.md) · [Flag](../science/flag.md)

From the repository root, run Python 3.10 or later with assertions enabled.

```sh
python3 verification/check_transfer.py
python3 -m pip install -r verification/requirements.txt
python3 verification/validate_physical.py
```

The first program uses only the standard library. The second uses NumPy and SciPy. Neither needs data files. The printed decimals below are rounded.

| Excess correlation | Rotations | Minus the qubit PT singlet expectation | Flag negativity |
|---|---|---|---|
| 0 | 14 | −0.0000000369885 | 0 |
| 0.01 | 14 | 0.000668505138 | 0.005076139555 |
| 0.0001 | 27 | 0.000003573646 | 0.000050007501 |

The brightness is $`n=1/2`$ on both sides. PT means partial transpose. A negative number in the third column means the singlet test gives no positive lower bound. At the boundary the source itself is separable. For these rotation channels the two-qubit output has equal single-excitation populations by exchange symmetry. Opposite phase rotations of the modes leave the input invariant and the transfer respects them. Thus the only possible off-diagonal pair connects $`|00\rangle`$ and $`|11\rangle`$. The coherence below is nonnegative. After PT the singlet gives the smaller eigenvalue of the single-excitation block, so taking the positive part of the score gives the negativity.

## Exact arithmetic

[check_transfer.py](check_transfer.py) compares squared amplitudes for each residual photon label in the singlet projection. Before subtraction both amplitudes are real and nonnegative. The tests find exact cancellation for every collective occupation through $`K`$ and positive leakage at $`K+1`$ for the two cutoffs tested.

A second calculation starts directly from the physical density matrix. Set

```math
D=(1+n)^2-c^2,\qquad A=c/D,\qquad B=1-(1+n)/D .
```

Use the unnormalized coherent-state kernel. With independent variables $`x,y`$ for the bra and $`u,v`$ for the ket it is

```math
\frac1D\exp\!\big[A(xy+uv)+B(xu+yv)\big].
```

To see this, the normalized coherent diagonal divided by $`\pi^2`$ is the heterodyne distribution. Adding independent vacuum measurement noise gives the complex covariance of the first outcome and the conjugate of the second with diagonals $`1+n`$ and off-diagonals $`c`$. Inverting this two-by-two matrix gives determinant factor $`1/D`$ and exponent with diagonal coefficient $`-(1+n)/D`$. Removing coherent normalization adds one to that coefficient. Equating the independent powers of the outcomes and their conjugates identifies every matrix element, with square-root factorials restored.

For the population $`P_{ij}`$ and neighboring coherence $`C_{ij}=\langle i,j|\rho_\delta|i+1,j+1\rangle`$, expansion gives

```math
\begin{aligned}
W_t&=\binom it\binom jt A^{2t} B^{i+j-2t}/D,\\
P_{ij}&=\sum_{t=0}^{\min(i,j)}W_t,\\
C_{ij}&=A\sqrt{(i+1)(j+1)}
\sum_{t=0}^{\min(i,j)}\frac{W_t}{t+1}.
\end{aligned}
```

The output coherence is the sum of $`C_{ij}`$ multiplied by $`\sqrt{(1-p_i)(1-p_j)p_{i+1}p_{j+1}}`$ over $`0\le i,j\lt K`$. The recurrence removes the square roots. Subtract the probability of only Alice being excited. That probability is her exact thermal excitation probability less the joint excitation probability $`\sum_{i,j=1}^K p_i p_j P_{ij}`$. Using the full marginal counts even trials where Bob receives more than $`K`$ photons. The flag score is $`C_{00}-P_{01}`$. These operations are rational for the parameters in the table.

## Independent physical simulation

[validate_physical.py](validate_physical.py) starts with two thermal states, exponentiates the two-mode squeezing generator in sectors of fixed photon-number difference, and applies both local channels as Kraus tensors. It checks the two occupations and the signed moment $`\langle ab\rangle`$, verifies the output density matrices, and diagonalizes each partial transpose. This route uses neither the signed thermal expansion nor the coherent-state kernel.

At excess 0 and 0.01 the program compares 28 and 36 oscillator levels per mode with absolute tolerance $`10^{-11}`$. It also compares the results with the reference values in the script. The occupation cutoff changes the generator near the edge. Agreement is an empirical stability check. The analytic estimates in [the converse](../science/converse.md) establish the all-channel claim.
