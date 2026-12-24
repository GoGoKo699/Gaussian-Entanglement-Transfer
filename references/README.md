# Which part of the transfer problem changes?

[Theorem](../science/README.md) · [Learning guide](../learning/README.md) · [Bibliography](sources.bib)

## Closest transfer models

[Son, Kim, Lee and Ahn](https://arxiv.org/abs/quant-ph/0110151) couple two atoms locally to cavity modes supplied by squeezed light. Their excitation exchange is the natural starting point for the [qubit device](../science/receiver.md). A resonant Jaynes–Cummings pulse ties all doublet angles to one duration. The construction here programs a different angle in each addressed doublet.

[Paternostro, Adesso and Campbell](https://arxiv.org/pdf/0907.4925) express transfer through Fock matrix elements and analyze a two-mode squeezed thermal example. Equations (8)–(10) and Fig. 3 are particularly close. Their output can remain separable for large ranges of interaction times even while the field is entangled. That observation leaves open whether another local receiver could keep a fixed fraction. Our [upper bound](../science/converse.md) takes a supremum over all trace-preserving local channels separately at every source parameter.

[Retzker, Cirac and Reznik](https://arxiv.org/abs/quant-ph/0408059) use alternating spin couplings to position and momentum to transfer motional ground-state entanglement to ions. [Simidzija, Jonsson and Martín-Martínez](https://arxiv.org/abs/1803.11214) derive restrictions on the interaction structure needed for extraction. The present limit constrains the final memory dimension even when the interactions themselves are unrestricted.

Experiments with a [continuously driven squeezed microwave reservoir](https://arxiv.org/abs/2510.07139) show that separated qubits can acquire stationary entanglement. A stream of field modes provides different resources from the single received pair considered here.

## Inputs from entanglement theory

[Simon](https://arxiv.org/abs/quant-ph/9909044) identifies the momentum reflection associated with partial transpose. [Vidal and Werner](https://arxiv.org/abs/quant-ph/0102117) introduce the trace-norm measure used here. [Weedbrook and coauthors](https://arxiv.org/abs/1110.3234v1) review the Gaussian machinery in Sec. II. The [learning guide](../learning/README.md) converts the quadrature and negativity conventions.

[Giedke, Duan, Cirac and Zoller](https://arxiv.org/abs/quant-ph/0104072) characterize distillability of bipartite Gaussian states by nonpositivity of the partial transpose. Distillation can use classical communication and many copies. It does not give the optimal unconditional negativity of one output pair from one input pair under independent local channels. The [binary messages](../science/flag.md) change that very constraint.

## The analytic ingredient

The omitted-values step uses Montel's theorem for meromorphic functions. See Lukas Geyer, [*Complex Dynamics*, Theorem 6.4, p. 12](https://www.math.montana.edu/geyer/2016-fall-m597/materials/s2016-complex-dynamics-notes.pdf#page=12). We use the derivative implication of Marty's criterion. To recover that implication directly, suppose the derivatives were unbounded at points in a compact subdisk. Pass to a subsequence of points converging inside the disk and a subsequence of maps converging locally uniformly in spherical distance. Rotate the limiting value at that point to zero. In a small neighborhood all late maps then take bounded values in the same affine chart. Cauchy's estimate bounds the derivatives there, a contradiction.

The application here uses the three fixed Pauli bases to reduce all possible receiver maps to eight choices of omitted triples. The [proof](../science/converse.md) also needs the thermal tail, a quantitative estimate on near-purity and a separate bound for nearly product test vectors. The comparison above identifies relevant prior models and ingredients. It cannot establish exhaustive priority.
