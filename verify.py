"""Independent Schur multiplicities and two-copy overlap integration."""
from math import comb, sqrt
from fractions import Fraction as F

for b in range(1, 19):
    for eta in [F(0), F(1, 16), F(1, 3), F(1)]:
        u, v = (1+eta)/2, (1-eta)/2
        mass = moment = collision = F(0)
        affinity = 0.
        for i in range(b//2+1):
            mult = comb(b, i) - (comb(b, i-1) if i else 0)
            twice_j = b-2*i
            rank = mult*(twice_j+1)
            prob = mult*sum(u**(b-l)*v**l for l in range(i,b-i+1))
            fair = F(rank, 2**b)
            mass += prob
            moment += prob*F(twice_j*(twice_j+2)-3*b, 2)
            collision += prob**2/fair
            affinity += sqrt(prob*fair)
            if b == 2 and i == 1:
                assert prob == (1-eta**2)/4
        assert mass == 1
        assert moment == comb(b, 2)*eta**2
        assert collision == sum(F(comb(b,j), j+1)*eta**(2*j) for j in range(0,b+1,2))
        if b == 1 or eta == 0:
            assert collision == 1
        else:
            assert affinity < 1
print("PASS exact sector probabilities, collision integral and pair signal")
