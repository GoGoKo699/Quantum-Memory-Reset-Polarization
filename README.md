# Quantum memory powered by uncalibrated resets

**How many logical qubits can a refrigerator sustain if its polarization axis changes every tick?**

A batch of b reset spins with polarization η has an effective purity supply of order bη² min(1,bη²) for b at least two. With independent depolarization probability p per tick, dividing this supply by p gives the sustainable logical width once the initial purity has faded.

Two spins share a direction even if nobody knows it. Their singlet probability differs from that of a completely mixed pair by η²/4. This produces a fourth-power storage law for weak pairs. A single reset spin per tick supplies no guaranteed purity.

The memory must fit a bank of b/p spins. The construction uses ideal global controls and sufficiently weak depolarization. Its lifetime is exponential in the effective width in units of one bank cycle. The converse bounds width and includes the cold-start term.

## [The gate cost of weak reset pairs](science/weak-pair-gates.md)

Storing order √B qubits for B² ticks with one weak pair per tick requires at least order B² T or inverse T gates, even with an unrestricted decoder. The [joint analysis](science/weak-pair-gates.md) connects this model with [Measurement-Free-Memory-Cost](https://github.com/GoGoKo699/Measurement-Free-Memory-Cost).

## Read and check

Start with [the physical model and theorem](science/model.md) or go directly to [the proof](science/result.md). The [source comparison](references/README.md) identifies the inherited tools. For a guided route, use [the learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).

Run `python3 verify.py` from this directory. The checks reconstruct exact spin-sector probabilities from their multiplicities for batches up to 18 spins. See [requirements and expected output](verification/README.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
