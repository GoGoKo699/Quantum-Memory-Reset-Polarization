# How many weak resets can a Clifford circuit use?

**A quadratic number of T gates is necessary.** On 2B spins, take B² rounds of independent depolarization with replacement probability 1/B per site. After the noise in each round allow at most one fresh pair. Its spins have a common hidden direction and polarization $`B^{-1/8}`$ and are conditionally independent. The direction can be different in every round. All controls are fixed, with arbitrary Clifford gates and t single-qubit T or inverse T gates in total. There are no other clean replacements, retained observations, or protected registers inside the memory. Allow arbitrary encoding and final decoding. Storing $`k=\lfloor c\sqrt B\rfloor`$ qubits for any fixed $`c>0`$ at worst-case half-diamond error at most 0.1 requires $`t=\Omega_c(B^2)`$.

The key is to track the entropy deficit of just the Pauli observables that can still affect the answer. A reset can contribute new purity to them only if deleting its coordinates loses a binary dimension. Those losses have a single budget over the entire storage interval.

## Which resets can contribute?

Average the directions independently and uniformly. A uniform guarantee survives this average. The independent fresh state and its entropy deficit in bits obey

```math
\omega=\frac{I+ B^{-1/4}(XX+YY+ZZ)/3}{4},\qquad
a=2-S(\omega)\le\log_2(4\mathrm{Tr}\,\omega^2)
=\log_2(1+1/(3\sqrt B)).
```

Here adjacent letters denote tensor products. The second moment of the unit vector is the identity divided by three. The entropy inequality follows from Jensen's inequality.

On N spins identify Pauli labels modulo phase with a binary vector space of dimension 2N. For any subspace V, let $`E_V`$ retain precisely the Pauli coefficients with labels in V. This is a unital channel, the uniform conjugation average over the symplectic orthogonal complement. We include **all** observables of a reference R by applying the identity there.

Begin immediately before final decoding with the full physical space of labels. Work backwards.

* Pull back through Cliffords by their invertible label maps. For a T or inverse T, enlarge V by the single Z label on its wire. Conjugation mixes only labels differing by this Z.
* Keep V at product depolarization, which acts diagonally.
* At a reset of A, project V onto all the other coordinates and put zeros on A. Call the result W. Mark this reset if the projection has nonzero kernel on V.

For each step with channel F, before-space W and after-space V, the identity $`E_V F E_W=E_V F`$ holds by pulling back each retained observable. In particular, at a reset the pullback is a scalar times the projected Pauli. Thus one may insert these projections throughout without changing the final output. If J resets are marked, dimension accounting gives

```math
J\le\sum_{\rm resets}(\dim V-\dim W)\le 2N+t.
```

The same argument with only r designated output spins starts from 2r. It works without any commutativity assumption on V.

## A deficit that must survive every cut

Use a k-qubit Bell input with untouched reference. At every cut in the projected process put $`d=N+S(R)-S(RM)`$, where M is the physical memory. This is relative entropy to the product of its reference marginal and a maximally mixed memory. Initially $`d\le N+k`$. Unitaries and projections do not increase d.

At an unmarked reset the channel $`E_V F`$ is unital. Indeed applied to maximally mixed input it can retain no nonidentity term of the new pair, because each such label would lie in the projection kernel. Data processing therefore gives no increase even with the reference. At a marked reset discarding the old A can only decrease the deficit measured on the remaining spins. Inserting the fresh pair then adds a, and projecting can only lower it. This proves the proposed bank bound $`r-S(\rho_{\rm out})\le(2r+t)a`$ for r spins extracted from independent pairs with otherwise maximally mixed workspace. One can load those pairs at the beginning by replacements before any gates. A pure extra workspace would need its own initial charge.

At each noise layer d contracts by a factor at most $`1-1/B`$. Expand over randomly surviving sites U. Conditioned on U the deficit is $`|U|-S(M_U|R)`$. In the chain rule each retained site has conditional entropy at least that given R and **all** earlier sites, by strong subadditivity. Average and use concavity of entropy for the actual mixture. This argument is valid for negative conditional entropies.

At every cut the projected state still gives the same final Bell test. The mutual information across R and M is at most d and cannot increase through the remaining circuit. Test the decoded state and the product of its marginals for Bell overlap. They pass with probabilities at least 0.9 and exactly $`4^{-k}`$ respectively. Relative entropy data processing gives $`d\ge 1.8k-h_2(0.1)`$ throughout. This is why a final decoder with access to the entire bank poses no problem.

Sum the actual losses at all noise layers, bounding the total increase by the one budget above. For N = 2B,

```math
 B(1.8k-h_2(0.1))\le 2B+k+(4B+t)\log_2(1+1/(3\sqrt B)).
```

This proves the claim. Charging every reset at every cut, or tracking only a designated bank of clean outputs, would miss the conclusion.

## Scope and comparison

The [weak-pair construction](https://github.com/GoGoKo699/Quantum-Memory-Reset-Polarization/blob/0b330a259ebd6c7833afc7feec2c962977910dd8/science/result.md) supplies order √B qubits for the required time at small c under unrestricted ideal unitaries. Fixed-register [universality](https://arxiv.org/abs/quant-ph/9906054) allows their approximation with total extra error below 0.01 by telescoping. This gives no quadratic gate upper bound. The [Pauli envelope method](https://github.com/GoGoKo699/Measurement-Free-Memory-Cost/blob/f07ab1b53cf3f550ef2a52b8eb9b4174fa177657/science/pauli_envelopes.md) tracks input dependence. Here the envelope stays deterministic through noise and the rank lost at a reset prices fresh entropy deficit. This extends the entropy argument for [depolarization without replenishment](https://arxiv.org/abs/0904.4861) to a gate-limited supply.

## Reproducing the example

Run `python3 verification/check_weak_pair_gates.py` from the repository root. The [check](../verification/check_weak_pair_gates.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Quantum-Memory-Reset-Polarization/tree/0b330a259ebd6c7833afc7feec2c962977910dd8/science) and the [second model](https://github.com/GoGoKo699/Measurement-Free-Memory-Cost/tree/f07ab1b53cf3f550ef2a52b8eb9b4174fa177657/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
