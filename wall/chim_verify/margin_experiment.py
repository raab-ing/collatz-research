"""
Margin experiment: least parity-word realizer r_w vs descent threshold T.

For contracting parity word (2^j > 3^s): descent at word end iff n > T = B/(2^j-3^s).
margin = r_w / T  (>1 => least realizer descends; <=1 => least realizer survives word).

Families:
  A) one-defect valuation words 1^U q 1^V   (control)
  B) random valuation words, k steps, vals 1..Vmax
  C) barely-contracting: parity words with s odd, j = ceil(s*log2(3))+delta
     realized as valuation words (need j-s even splits etc.) -- approximate via
     random words filtered by small (2^j-3^s)/2^j
"""
import random, sys
from fractions import Fraction
from realizer_threshold import realizer_and_threshold, parity_word_from_valuations, one_defect_parity

LOG2_3 = 1.584962500721156

def margin_of(w):
    r_w, T, j, s, con, B = realizer_and_threshold(w)
    if not con or T is None or r_w == 0:
        return None
    return float(Fraction(r_w, 1) / T), r_w, T, j, s

def scan_words(words, label, keep=20):
    rows = []
    ncon = 0
    for w in words:
        m = margin_of(w)
        if m is None:
            continue
        ncon += 1
        marg, r_w, T, j, s = m
        rows.append((marg, r_w, T, j, s, w))
    rows.sort(key=lambda x: x[0])
    print(f'=== {label}: {ncon} contracting words ===')
    for x in rows[:keep]:
        print(f'  margin={x[0]:10.4f} j={x[3]} s={x[4]} r_w={x[1]} T={float(x[2]):.4g} w={"".join(map(str,x[5]))}')
    bad = [x for x in rows if x[0] <= 1.0]
    print(f'  margins<=1 (least realizer survives): {len(bad)}')
    for x in bad[:10]:
        print(f'    !! margin={x[0]:.4f} j={x[3]} s={x[4]} w={"".join(map(str,x[5]))}')
    if rows:
        import statistics
        ms = [x[0] for x in rows]
        print(f'  margin min={ms[0]:.3f} median={statistics.median(ms):.3f} max={ms[-1]:.3f}')
    return rows

if __name__ == '__main__':
    random.seed(12345)
    # A) one-defect grid (contracting only)
    wordsA = []
    for U in range(1, 13):
        for V in range(1, 13):
            for q in range(2, 25):
                w = one_defect_parity(U, q, V)
                j = len(w); s = sum(w)
                if (1 << j) > pow(3, s):
                    wordsA.append(w)
    scan_words(wordsA, 'A: one-defect 1^U q 1^V contracting', keep=12)

    # B) random valuation words
    wordsB = []
    for _ in range(30000):
        k = random.randint(3, 14)
        v = [random.randint(1, 7) for _ in range(k)]
        w = parity_word_from_valuations(v)
        if len(w) > 60:
            continue
        wordsB.append(w)
    scan_words(wordsB, 'B: random valuation words', keep=15)

    # C) barely-contracting search: random words, keep smallest relative gap
    wordsC = []
    tries = 0
    while len(wordsC) < 4000 and tries < 400000:
        tries += 1
        k = random.randint(4, 16)
        v = [random.randint(1, 6) for _ in range(k)]
        w = parity_word_from_valuations(v)
        j = len(w); s = sum(w)
        if j > 90:
            continue
        d2 = (1 << j); n3 = pow(3, s)
        if d2 > n3 and (d2 - n3) * 1000 < d2:   # within 0.1% of boundary
            wordsC.append(w)
    scan_words(wordsC, 'C: near-boundary contracting words', keep=15)
