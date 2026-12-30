# Earlier results and the present question

How many logical qubits can a refrigerator sustain if its polarization axis changes every tick?

### Pastawski2009 · Fernando Pastawski, Alastair Kay, Norbert Schuch and Ignacio Cirac

[How long can a quantum memory withstand depolarizing noise?](https://arxiv.org/abs/0904.4861)

The entropy argument limits strictly reversible protection under depolarization. Here the time-dependent supply has an entropy budget of its own. The proof contracts old purity separately from adding the new batch.

### Baumann2026 · Markus Baumann, Jonas Stein and Claudia Linnhoff-Popien

[The Fundamental Memory Ceiling of Noisy Quantum Reservoirs](https://arxiv.org/abs/2610.26228)

The preprint abstract gives a lifetime law for fresh inputs and an entropy-removal approach. Our question is the number of arbitrary quantum inputs maintainable from a batch of uncalibrated nonpure spins. The conversion of polarization correlations to reliable resets and the worst-direction guarantee are needed even given an entropy ceiling.

### Nayak2024 · Anuj K. Nayak, Eric Chitambar and Lav R. Varshney

[Reliable Quantum Memories with Unreliable Components](https://arxiv.org/abs/2406.05599)

This work studies stable storage rates with computation complexity in the accounting. We allow ideal global control and isolate the entropy source. Positive-rate stabilizer coding is used as an ingredient.

## Related scientific accounts

[Measurement-Free-Memory-Cost](https://github.com/GoGoKo699/Measurement-Free-Memory-Cost) counts persistent data and syndrome registers under noise and studies continuing gate costs. It permits fresh preparations in its control model. Here the supplied reset state and throughput constrain error correction.

[Unknown-Axis-Ergotropy](https://github.com/GoGoKo699/Unknown-Axis-Ergotropy) optimizes mean discharge with one fixed unknown orientation. This memory instead consumes fresh batches with independently arbitrary directions and needs high-fidelity purity extraction.

## Scope of the comparison

One needs an axis-independent way to convert the accumulated bias to almost pure bits while every stored spin is itself exposed to noise. The proof builds a high-probability small subspace of a whole reset bank and charges both the bank and the syndrome replacements. This is a focused comparison with the sources listed here.

John Watrous, [*The Theory of Quantum Information*, 2018, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) supplies the [educational starting point](../learning/BRIDGE.md).

[Structured bibliography](sources.json) · [Return to the proof](../science/result.md)
