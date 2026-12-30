# From the textbook to the experiment

John Watrous, [*The Theory of Quantum Information*, 2018, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf). Use the sections on von Neumann entropy and strong subadditivity. The entropy deficit of an n-qubit register is n minus its entropy in bits. This quantifies its remaining capacity to absorb randomness.

## A first calculation

For a reset pair of polarization one half, the singlet probability is 3/16 instead of 1/4. This follows because the SWAP expectation on identical spins is their purity, 5/8. A singlet projector is half of identity minus half of SWAP. The answer survives every common rotation.

## What remains to be proved

One needs an axis-independent way to convert the accumulated bias to almost pure bits while every stored spin is itself exposed to noise. The proof builds a high-probability small subspace of a whole reset bank and charges both the bank and the syndrome replacements.

[Follow the 30 milestones](MILESTONES.md) · [Model](../science/model.md) · [Proof](../science/result.md)
