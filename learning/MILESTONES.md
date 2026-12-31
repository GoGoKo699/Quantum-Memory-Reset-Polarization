# 30 milestones

Ten background steps connect polarization to information capacity. Twenty further steps show how to make and spend a usable purity budget on the same noisy hardware.

Within each phase, the preceding step supplies the starting point for the next question. The second phase uses the whole first phase. Each target identifies the inference to carry forward.

## Background and preliminaries

Use [Watrous, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), the [worked bridge](BRIDGE.md) and the [model](../science/model.md).

**M01 · What is polarization?** Identify the two eigenvalues of a single reset spin.

**M02 · Why can one uncalibrated spin become useless?** Average its direction over rotations and find the maximally mixed state.

**M03 · What survives in a pair?** Connect the singlet probability to the squared length of the Bloch vector.

**M04 · How much randomness fits in a bank?** Express the entropy deficit relative to the uniform register.

**M05 · Why does discarding a subsystem matter?** Use the entropy chain rule to bound the purity gained on replacement.

**M06 · How does independent depolarization act?** Expand the channel as a random subset of replacements.

**M07 · What can conditioning reveal?** Compare entropy given all previous positions with entropy given a retained subset.

**M08 · Why use classical messages in a quantum converse?** Relate basis-state recovery to the required distinguishability.

**M09 · What is a syndrome?** Identify the classical error information left behind by a unitary decoder.

**M10 · Which resources are charged?** Track the logical payload, auxiliary positions, available resets and the transient cold start together.

## Mechanism and result

Follow [the proof](../science/result.md) in the order below. Use [the finite checks](../verification/README.md) to test examples and [the source comparison](../references/README.md) to place the contribution.

**M11 · Why randomize the axes in the converse?** Pass from a uniform guarantee to one averaged sequence without granting side information.

**M12 · Where does the fourth power enter?** Evaluate the two-copy overlap as an angular integral and remove the odd term.

**M13 · Which upper bound applies when the signal is stronger?** Compare single-spin entropy with the collision estimate.

**M14 · How quickly does stored purity fade?** Average the chain-rule estimate over independent replacements.

**M15 · What accumulates after T ticks?** Sum a geometric series for injected entropy deficits and retain the initial term.

**M16 · How does this bound logical width?** Apply the information bound to a uniform message and account for decoding error.

**M17 · How long can a bank fill?** Choose a fraction of a depolarization time and calculate the oldest polarization.

**M18 · Why split each row?** Select the group size that keeps the total squared polarization bounded.

**M19 · Which observable ignores the axis?** Express the pair-exchange sum using total spin squared.

**M20 · How large is the signal?** Count pairs contributing to its mean shift.

**M21 · What controls noise in this observable?** Separate identical, overlapping and disjoint terms of its square.

**M22 · How does a mean gap select a subspace?** Convert the mean and second moment into an affinity bound.

**M23 · Why multiply affinities?** Use independence at fixed directions and direction-invariance of the sector law.

**M24 · How small is the selected space?** Compare likelihoods under the product source and the maximally mixed state.

**M25 · Where do the clean bits appear?** Map that space by a unitary and bound marginal trace distance.

**M26 · Which code fits?** Use a Pauli counting bound to choose positive rate and positive correctable fraction.

**M27 · How many errors accrue during filling?** Convert the composite depolarization into a binomial weight bound.

**M28 · How is the spent syndrome removed?** Follow the swaps and the full bank overwrite across two successive cycles.

**M29 · How does reliability accumulate?** Telescope errors with an untouched reference over exponentially many cycles.

**M30 · Which regime matches the converse?** Compare the initial transient, unknown-axis width and calibrated-axis benchmark under the same storage budget.

[Return to the question](../README.md)

## Applying the final milestone to [the gate cost of weak reset pairs](../science/weak-pair-gates.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) (Cambridge, 2018) for entropy, relative entropy and the cost of compressing a distribution. Average the hidden axis and compare the pair’s entropy deficit with the deficit lost at each noise layer. Compare your calculation with the [finite check](../verification/check_weak_pair_gates.py).
