# How much entanglement fits in two qubits?

Two distant labs each receive one mode of a light field. Each must keep a single quantum memory and discard everything else. The labs cannot exchange messages. **With a qubit at each end, the fraction of weak entanglement they can keep goes to zero. With one extra level at each end, they can keep a finite fraction.**

This statement holds for one symmetric two-mode squeezed thermal state as its input negativity $`\varepsilon`$ tends to zero at fixed mean photon number $`n\gt0`$ per mode. The labs know the state. They may redesign their local channels for every input. We count every trial, including failed transfers.

| Memory in each lab | Best output negativity | How to reach this order |
|---|---|---|
| Two levels | $`\Theta_n(\varepsilon/\log(1/\varepsilon))`$ | Tune a sequence of excitation-exchange rotations |
| Three levels | $`\Theta_n(\varepsilon)`$ | Keep a separate failure level |

The logarithm is the cost of squeezing the result into the final two qubits. Unlimited private workspace during the transfer cannot eliminate it. Exchanging one success bit each way also restores linear scaling with qubits.

[Theorem and proof map](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Checks](verification/README.md)

## What the third level buys

Keep vacuum and one photon coherently as $`|0\rangle`$ and $`|1\rangle`$. Send every higher photon number to $`|2\rangle`$. Even if just one lab sees a high occupation, the resulting noise stays outside the two-level block that carries the entanglement. The output negativity of this particular device satisfies

```math
\lim_{\varepsilon\to0^+}
\frac{\mathcal N_{\rm flag}}{\varepsilon}
=\frac{1}{1+2n}.
```

No one checks the flags to select good runs. The device returns a pair of three-level systems on every trial.

## How the qubit receiver works

Start the qubit in its ground state. In the sector with $`k`$ excitations, rotate between $`|0,k\rangle`$ and $`|1,k-1\rangle`$. Choose the excitation probabilities recursively,

```math
p_0=0,\qquad
p_k=\frac{k}{K}(1-p_{k-1}),\quad 1\le k\le K.
```

Leave higher sectors alone and discard the field. The factor $`1-p_{k-1}`$ cancels a noise contribution at each step. About $`\log(1/\varepsilon)`$ programmed sectors suffice at fixed brightness. The construction assumes precise number-dependent control. The [upper bound](science/converse.md) allows arbitrary local operations, including measurements with internal feedback.

## A numerical example

At $`n=1/2`$ and pair correlation $`\langle ab\rangle=0.51`$, the input negativity is about 0.010204. The 14-rotation receiver gives 0.000669 and the three-level device gives 0.005076. These are attained values. The asymptotic theorem gives orders of magnitude for the optima.

Run the exact checks with Python 3.10 or later. The independent physical simulation also needs NumPy and SciPy.

```sh
python3 verification/check_transfer.py
python3 verification/validate_physical.py
```

The [verification guide](verification/README.md) explains the checks and their limitations. The fixed positive brightness assumption matters. A squeezed vacuum approaching vacuum follows a different path and can transfer a finite fraction into qubits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
