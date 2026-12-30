# Purity from an unknown direction

Use the [reset model](model.md). All constants below are absolute. Entropies are measured in bits unless a natural logarithm is displayed.

## How much entropy can a batch remove?

For a converse, draw each direction independently and uniformly. Any protocol good for all fixed schedules is good for the averaged channel. Each fresh batch now has density $\omega_b=\int\tau_u^{\otimes b}\,du$ with Haar probability measure. Write its deficit as $a_b=b-S(\omega_b)$. Convexity of relative entropy gives

```math
 a_b\le b\left[1-h_2((1+\eta)/2)\right]\le C b\eta^2 .
```

For a sharper bound use the collision entropy. Two independent uniform directions have a dot product uniform on the interval from −1 to 1, so

```math
 2^b\mathrm{Tr}\,\omega_b^2
 =\frac12\int_{-1}^1(1+\eta^2 x)^b\,dx
 =\sum_{j=0}^{\lfloor b/2\rfloor}
 \binom{b}{2j}\frac{\eta^{4j}}{2j+1}.
```

The logarithm base two of this quantity bounds $a_b$ above. For $B\le1$ the sum beyond 1 is bounded by $\sum_{j\ge1}B^{2j}/(2j)!=O(B^2)$. In particular $a_1=0$. Replacing b spins adds at most $a_b$ to the full deficit, since discarding b positions can reduce entropy by at most b bits.

## Losing yesterday's purity

On an n-spin density $\rho$, write $d(\rho)=n-S(\rho)$. Depolarization contracts this deficit by at least the factor needed here,

```math
 d(\mathcal D_p^{\otimes n}(\rho))\le(1-p)d(\rho).
```

Expand as random replacement by maximally mixed spins and use entropy concavity. For the retained subset R, the chain rule and strong subadditivity bound $S(\rho_R)$ below by the sum over retained positions of their conditional entropies given **all** earlier positions in a fixed ordering. Averaging gives at least $(1-p)S(\rho)$. Replaced spins contribute pn more bits on average.

Apply this to each computational-basis message. After T ticks each deficit is at most $n(1-p)^T+a_b/p$. A uniform k-bit message decoded with error at most 1/10 requires at least $0.9k-h_2(0.1)$ bits of information by Fano's inequality. Holevo's bound caps that information by the mean deficit. For integer $k\ge1$ the lower bound exceeds $0.4k$, proving the converse. This argument charges a noisy classical record like any other stored register.

## Turning a reset bank into clean qubits

Let $g=\lfloor a/p\rfloor$ with small fixed a and $p_0\le a/2$. Reserve bg positions for one bank. Replace one whole row per tick in a fixed rotation. At the end of g ticks, each row is a product with polarization $r=(1-p)^t\eta$ at known age $0\le t\lt g$. In particular $r\ge(1-a)\eta$. The bank is independent of all earlier data, since every position has been overwritten and no couplings touch that bank during filling.

For $\eta\gt0$, split each row into groups of size

```math
 s=\min\{b,\max\{2,\lfloor\eta^{-2}\rfloor\}\}.
```

Ignore leftover positions. For one group use the spectral projectors of the rotation-invariant observable

```math
 A=\sum_{i\lt j}\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j.
```

This observable is twice total-spin squared minus $3s/2$. Let P be its outcome distribution in the row product and Q its distribution for the maximally mixed group. Neither depends on the unknown axis. The mean gap is $\binom s2 r^2$. Both second moments are at most $C s^2$. Indeed the terms with identical pairs have bounded expectation, overlapping pairs cost $O(r^2)$ each by the two unshared single-site means, and disjoint pairs contribute $r^4$. Count respectively $O(s^2), O(s^3), O(s^4)$ terms and use $sr^2\le2$.

Let $A_x$ be the measured value and $\mathcal A(P,Q)=\sum_x\sqrt{P_{x}Q_{x}}$ the affinity. Apply Cauchy–Schwarz to the difference of expectations written with factors $\sqrt P-\sqrt Q$ and $A_x(\sqrt P+\sqrt Q)$. Then

```math
 1-\mathcal A(P,Q)\ge c\,s^2r^4 .
```

These are subspace probabilities, so no measurement record is required. Conditional on any fixed schedule the product of all projectors has product probabilities. Uniformly in that schedule the total affinity is at most

```math
 \exp[-c g\lfloor b/s\rfloor s^2\eta^4]\le e^{-c'W}.
```

For the last inequality use $s=b$ in the weak group regime and $s=\Theta(\eta^{-2})$ when there are many groups.

Keep the joint outcomes for which the product probability under P exceeds that under Q. The sum of missed P probability and accepted Q probability is bounded by the affinity. Thus the selected subspace captures at least $1-e^{-c'W}$ signal mass and has relative dimension at most $e^{-c'W}$. A fixed unitary maps that subspace into the span with the first $\lfloor c'W/\ln 2\rfloor$ bits zero. The extracted subsystem is within trace distance $e^{-c'W/2}$ of all zeros by the pure-state fidelity bound. No assumption of diagonality in a chosen basis was needed.

For a pair, the singlet has probability $(1-r^2)/4$ instead of $1/4$. Squaring this quadratic shift explains the weak-polarization fourth power. Using disjoint pairs irrespective of b would miss a factor of order b in the weak large-b regime.

## Paying for every recovery

Use a block of $m=\lfloor c_1 W\rfloor$ data qubits with $c_1$ small enough that $m+bg\le n$ and the bank produces at least m clean positions. Choose a binary stabilizer code of positive rate correcting all Pauli errors of weight at most $\lfloor\delta m\rfloor$ for some fixed small $\delta$. Such codes follow directly by a union bound. Under a uniform Clifford rotation of a fixed code encoding $\lfloor m/2\rfloor$ qubits, each nonidentity Pauli belongs to the normalizer with probability at most $2^{-\lceil m/2\rceil}$. The number of candidates of weight at most $2\delta m$ has exponential rate $h_2(2\delta)+2\delta\log_2 3$, which can be made less than 1/2.

During one filling period the data see independent Pauli errors with nonidentity probability at most $3a/4$. Choose a small enough that this is below $\delta/2$. A binomial tail bounds uncorrectable weight by $e^{-c_2m}$. There is a unitary decoder on these m positions sending each correctable error subspace to the original logical state times a syndrome. This follows by orthogonality of the error translates for the chosen code and extension of the isometry. Swap the syndrome into extracted positions, then re-encode with the cleaned positions.

The next fill overwrites all bank positions, including the spent syndrome and any residual correlations. During the first period the original encoding uses the cold start. The last partial period uses an ordinary final decoder. Trace distance is contractive even with a reference, and the bad Pauli probability bounds the corresponding half-diamond error. Telescoping over at most $e^{cW}$ periods proves the claim for small enough c.

If the axis were given, rotate each row to the known basis and replace the group test by independent one-spin Z outcomes. Their affinity to fair outcomes is at most $1-c r^2$. The same construction gives order $b\eta^2/p$, matched by the unaveraged deficit bound. Neither construction promises efficient synthesis of the ideal global unitaries.

[Return to the setup](../README.md)
