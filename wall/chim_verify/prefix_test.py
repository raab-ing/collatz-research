import sys, math
sys.set_int_max_str_digits(100000)
# For each record n: compute bubble decomposition (a_1..a_k, skel),
# then c(a) mod 3^A for the full sequence AND each prefix.
# Q(a) = sum_j (2^{a_j}-3^{a_j}) * 2^{j+A_j} * 3^{A-A_{j+1}}
# c(a) = -Q * 2^{-(k+A)} mod 3^A   (indices 0-based carefully)

def bubble_decomp(n):
    # returns (A, k, [a_j], skel_n) replicating the C recursion
    # From recursion: cur = 2*(2/3)^a * vp + (2/3)^a - 1 per level
    # We need the actual a_j: strip leading 1-runs? Let's derive from n's orbit.
    # Simpler: use the known relation n*3^A = 2^{k+A}*skel + Q(a).
    # Get a_j by simulating: the decomposition strips runs of 1s (bubbles) from parity word.
    # Parity word of n under accelerated map: bit=1 means odd step (3v+1)/2.
    # A "bubble" = maximal run of 1s? a_j = length of j-th run of consecutive odd steps?
    # From EXPONENT_DICTIONARY: letter a_i encodes "1"+"0"^{a_i-1}" -> a_i = gap between 1s?
    # Actually bubble length a = number of consecutive... let me just extract via orbit:
    # The meander word: positions of 1-bits. a_j likely = number of steps in j-th "bubble".
    # From defect.c: it read "n E" and computed a_j itself. Reimplement:
    pass

# Too complex to reimplement reliably in Python quickly.
# Instead: modify approach - read defect.c to see how a_j extracted, then port minimal version.
