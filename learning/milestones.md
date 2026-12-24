# Thirty milestones in the transfer problem

[Learning guide and review](README.md) · [Proof map](../science/README.md) · [Checks](../verification/README.md)

The first 12 questions assemble the optics, channel model and entanglement measure. The next 18 connect a receiver design to a bound that allows every local channel. The longer second phase spends time on both sides of the optimization. Section numbers point to [Weedbrook et al., version 1](https://arxiv.org/pdf/1110.3234v1). The linked project pages supply the arguments beyond the review.

## Background · M01–M12

### M01 · What does a memory keep?

Separate the outgoing memory from the residual field and apparatus. Losing the latter turns a reversible interaction into a channel.

Starting point · II.A · [Signed spectrum](../science/spectrum.md)

### M02 · Why label the field by photon number?

Relate the number basis to the two possible paths of one excitation. Total excitation labels the independently programmable rotations.

Builds on M01 · II.B.1 · [Qubit receiver](../science/receiver.md)

### M03 · How bright is a thermal mode?

Relate mean occupation to geometric photon weights. Use the tail to estimate how many levels a receiver must address.

Builds on M02 · II.B.1 · [Signed spectrum](../science/spectrum.md)

### M04 · How do coherent states encode a complex number?

Expand an amplitude in number states and explain why two finite amplitudes always overlap. This restricts the qubit images of a channel.

Builds on M02 · II.B.2 · [Channel bound](../science/converse.md)

### M05 · Can a noisy beam be a mixture of pure states?

Recover thermal weights by averaging coherent states over a circular Gaussian. This will turn a single spectral sum into a family of local probes.

Builds on M03, M04 · II.B.1–2 · [Channel bound](../science/converse.md)

### M06 · Which second moments describe the source?

Translate the vacuum variance and read brightness and signed correlation from the covariance. Identify the physical interval allowed at fixed brightness.

Builds on M03, M04 · II.A.1, II.C.3 · [Signed spectrum](../science/spectrum.md)

### M07 · What produces the pair correlations?

Distinguish the initial thermal occupation from the final one under two-mode squeezing. This connects the prescribed covariance with a preparation.

Builds on M06 · II.B.7 · [Signed spectrum](../science/spectrum.md)

### M08 · What does a balanced beam splitter separate?

Track the signs of a single photon in the sum and difference modes. Explain why a joint change of coordinates need never be performed by the labs.

Builds on M02, M06 · II.B.6 · [Signed spectrum](../science/spectrum.md)

### M09 · What does a negative partial transpose measure?

Translate momentum reversal into a test on the number-basis matrix. Convert the trace norm into ordinary negativity without taking a logarithm.

Builds on M06 · II.D.1–2 · [Signed spectrum](../science/spectrum.md)

### M10 · How does local noise affect the test?

Conjugate the second channel's Kraus operators and use trace-norm contraction. This bounds every unconditional transfer by its input.

Builds on M01, M09 · II.D.2 · [Signed spectrum](../science/spectrum.md)

### M11 · Why does a single vector suffice for qubits?

Use product-vector positivity to exclude two negative eigenvalues. This turns the output measure into an optimization over tests.

Builds on M09, M10 · II.D.1–2 · [Signed spectrum](../science/spectrum.md)

### M12 · Which experiment is being optimized?

Combine one known pair, local channels, discarded records and equal final dimensions. Distinguish the cost of a final memory from control effort or heralded success.

Builds on M05, M07, M08, M10, M11 · II.C.3, II.D · [Proof map](../science/README.md)

## The transfer law · M13–M30

### M13 · What stays at the boundary?

Reconstruct the state from correlated coherent amplitudes. The beams carry finite thermal noise even as the partial transpose becomes positive.

Builds on M05, M12 · II.B.2, II.D.1 · [Signed spectrum](../science/spectrum.md)

### M14 · Where does the first negative weight live?

Diagonalize the transposed covariance in collective modes. Interpret the alternating operator as a signed expansion and identify its first odd sector.

Builds on M08, M09, M13 · II.B.6, II.C.1 · [Signed spectrum](../science/spectrum.md)

### M15 · Which positive signal can hide that weight?

Write the tested expectation as sector zero minus a weighted sector one plus a bounded tail. Explain why appreciable sector-zero noise rules out entanglement.

Builds on M11, M14 · II.D.2 · [Signed spectrum](../science/spectrum.md)

### M16 · What should a useful output cancel?

Apply the singlet to two equal qubit directions. Separate the cancellation for a common amplitude from the response to a relative excitation.

Builds on M04, M15 · II.B.2 · [Qubit receiver](../science/receiver.md)

### M17 · How is that cancellation programmed?

Match the ground and excited environment components one photon at a time. Derive the factor from the preceding ground probability.

Builds on M02, M16 · II.B.1–2 · [Qubit receiver](../science/receiver.md)

### M18 · Why is the second photon already decisive?

Resolve the two residual one-photon labels and compare their competing paths. A matched first rotation alone leaves a positive error at the next level.

Builds on M17 · II.B.6 · [Qubit receiver](../science/receiver.md)

### M19 · Which part of the one-photon gain is guaranteed?

Keep the collective vacuum term in the first odd sector. Track the vacuum probability and the transfer probability separately.

Builds on M14, M17 · II.B.1, II.B.6 · [Qubit receiver](../science/receiver.md)

### M20 · Why does a logarithmic cutoff suffice?

Balance the exponentially small uncanceled tail against the inverse-cutoff gain. Recover the lower bound and identify the required ideal control.

Builds on M03, M18, M19 · II.B.1 · [Qubit receiver](../science/receiver.md)

### M21 · How can every local device be tested at once?

Represent the two channels by isometries and contract just the memory outputs with a test vector. The remaining norm accounts for every discarded outcome.

Builds on M10, M15 · II.D.1 · [Channel bound](../science/converse.md)

### M22 · How does an average constrain a whole disk?

Use thermal weights in Cauchy–Schwarz to bound the response on every equal coherent input in a growing disk. Relate its radius squared to the logarithm.

Builds on M05, M21 · II.B.1–2 · [Channel bound](../science/converse.md)

### M23 · When must each memory be almost pure?

Relate a small tested norm to the smaller output eigenvalue using the Schmidt amplitudes of the test. Identify the exception for nearly product tests.

Builds on M11, M22 · II.D.2 · [Channel bound](../science/converse.md)

### M24 · Where does the analytic direction come from?

Project onto one environment vector and remove coherent normalization. Use the overlap with the center to show that the resulting ray never disappears.

Builds on M04, M23 · II.B.2 · [Channel bound](../science/converse.md)

### M25 · What constrains how quickly that direction can turn?

Rule out orthogonal image pairs throughout the disk. Connect omitted Pauli rays and normal families to a uniform derivative estimate.

Builds on M24 · II.B.2 · [Channel bound](../science/converse.md)

### M26 · How does a derivative detect one photon?

Differentiate a displaced entire vector, then separate parallel and perpendicular qubit components. Square the resulting bound and account for the Gaussian tail.

Builds on M14, M22, M25 · II.B.2, II.B.6 · [Channel bound](../science/converse.md)

### M27 · Can a nearly product test evade the bound?

Freeze each receiver at the target parameter. Compare the expectation at two nearby physical parameters to control its slope, even under retuning.

Builds on M15, M23, M26 · II.D.1 · [Channel bound](../science/converse.md)

### M28 · What does the extra level preserve?

Locate the negative eigenvector inside the successful block. Show why failure blocks do not dilute it beyond their probability weight and why exchanging bits also works.

Builds on M14, M20, M27 · II.D.1–2 · [Failure flag](../science/flag.md)

### M29 · What changes when the brightness vanishes?

Compare the correlation of the two photon counts for a pure squeezed vacuum with the noisy separable boundary. Explain why the same upper bound need not be uniform.

Builds on M07, M13, M28 · II.B.7 · [Failure flag](../science/flag.md)

### M30 · What has the dimension comparison established?

Connect the matching rates, ideal receiver cost, flag alternative, numerical evidence and fixed-brightness limit. Distinguish the order theorem from optimizing a constant or a pulse sequence.

Builds on M12, M20, M27, M28, M29 · II.B–D · [Proof map](../science/README.md)
