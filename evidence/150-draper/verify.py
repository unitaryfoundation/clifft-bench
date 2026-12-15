from hashlib import sha256
from pathlib import Path

import clifft
import numpy as np

p = clifft.compile(
    Path("workloads/circuits/draper_adder_16_basis.stim").read_text(), postselection_mask=[]
)
r = clifft.sample(
    p,
    262144,
    seed=20260818,
    threads=1,
    batch_size="auto",
    keep_records="syndromes",
    bit_packed=True,
)
assert r.detectors.shape == (262144, 0) and r.observables.shape == (262144, 5)
assert np.all(r.observables == r.observables[0])
print(clifft.version(), r.observables[0], sha256(r.observables.tobytes()).hexdigest())
for n in [
    1,
    7,
    8,
    9,
    15,
    16,
    17,
    24,
    25,
    32,
    33,
    40,
    41,
    48,
    49,
    56,
    57,
    63,
    64,
    65,
    73,
    97,
    120,
    128,
    129,
]:
    text = "H 0\nM 0\n" + "\n".join(f"OBSERVABLE_INCLUDE({i}) rec[-1]" for i in range(n))
    p = clifft.compile(text)
    kw = dict(threads=1, seed=427, keep_records="syndromes", batch_size=2048)
    a = clifft.sample(p, 2069, bit_packed=True, **kw)
    b = clifft.sample(p, 2069, bit_packed=False, **kw)
    np.testing.assert_array_equal(
        a.observables, np.packbits(b.observables, axis=1, bitorder="little")
    )
print("All width checks passed")
