# A reset source with a wandering axis

An active memory needs a place to put its entropy. A refrigerator that supplies weakly polarized spins can serve this purpose when their polarization is known. What if their common direction changes before it can be calibrated?

In each tick all n persistent spin halves independently undergo

```math
 \mathcal D_p(X)=(1-p)X+p\,\mathrm{Tr}(X) I/2.
```

After the noise the device may replace b designated spins with the product $\tau_u^{\otimes b}$, where $\tau_u=(I+\eta\,u\cdot\sigma)/2$, $0\le\eta\le1$. The unit vector u is common to that batch and may change arbitrarily each tick. The schedule of directions is hidden and fixed independently of the data. The guarantee is uniform over schedules. The device can ignore unwanted replacements by choosing where to put them.

Ideal global unitaries in the gaps are free. One may also use unital channels on the same register. No clean ancillas, measurements with retained free records, feedback from a noiseless controller or other entropy sinks are supplied during storage. Schedules and controls are fixed in advance. Encoding may start with n clean positions including the unknown payload. The final decoder is unrestricted. Count the whole noisy bank. The figure of merit is half the diamond distance from identity on k logical qubits, including correlations with any reference.

## Width after the initial purity has faded

Take $b\ge2$, $0\lt p\le p_0$ for a sufficiently small absolute constant and $n\ge b/p$. Define

```math
 B=b\eta^2,\qquad W=\frac{B\min(1,B)}{p}.
```

For any horizon T and storage error at most 1/10,

```math
 k\le C\left(n e^{-p T}+W\right).
```

For W above an absolute constant, $k\ge cW$ is achievable up to $\lfloor c'/p\rfloor\lfloor e^{cW}\rfloor$ ticks with error at most $e^{-cW}$, decreasing c if necessary. Recovery at an earlier prescribed time is allowed. Thus the order is sharp when the horizon also makes $n e^{-pT}=O(W)$. Enormous cold starts must keep that transient term. The result does not upper-bound the best lifetime.

With one reset per tick the W contribution in the converse is **zero**, regardless of polarization. With two resets and small polarization the effective budget is proportional to $\eta^4/p$. A known direction would give order $\eta^2/p$ for the same pair. Correlation within a batch is therefore a usable source of purity even when each averaged spin is maximally mixed.

[Proof and construction](result.md) · [Context](../references/README.md)
