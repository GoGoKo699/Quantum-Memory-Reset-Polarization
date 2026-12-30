# Reproduce the finite checks

From the project root, with Python 3.10 or newer using only the standard library, run

```sh
python3 verify.py
```

The checks reconstruct exact spin-sector probabilities from their multiplicities for batches up to 18 spins. For four rational polarizations, exact fractions test the mean exchange observable, the collision integral and the singlet probability. A floating-point comparison checks that the affinity drops below one whenever the batch carries a nonzero signal.

The last line begins with `PASS`. Run without the Python optimization flag so assertions remain active. The [analytic proof](../science/result.md) supplies the general claim.

[Source](../verify.py) · [Overview](../README.md)
