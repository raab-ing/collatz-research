"""Multiply both printed lines of every certificate in Lagarias's Monthly Table 1."""

import json
from fractions import Fraction
from math import prod


SOURCE = (
    "https://web.archive.org/web/20240615141543id_/"
    "https://maa.org/sites/default/files/pdf/upload_library/22/Ford/lagarias97.pdf#page=6"
)

# q, k, symbolic generator indices, expanded fractions. Each product is
# transcribed independently from p. 102. A superscript is spelled with ^.
# The printed claim is that each product equals 2^k * q.
ROWS = [
    (5, 2, "3^2 5 8 27 32 41",
     "11/7^2 17/11 26/17 83/55 98/65 125/83"),
    (7, 2, "3 8 11 71 99 107 123 132",
     "11/7 26/17 35/23 215/143 299/199 323/215 371/247 398/265"),
    (11, 2, "3^2 8 11 71 99 107 123 132",
     "11/7^2 26/17 35/23 215/143 299/199 323/215 371/247 398/265"),
    (13, 3, "3^2 5^3 8^2 11 71 99 107 123 132",
     "11/7^2 17/11^3 26/17^2 35/23 215/143 299/199 323/215 371/247 398/265"),
    (17, 2, "3^2 5 8 27 32 41 47 71 107",
     "11/7^2 17/11 26/17 83/55 98/65 125/83 143/95 215/143 323/215"),
    (19, 5, "3^4 5^2 8^2 12 27^2 32^2 41^2",
     "11/7^4 17/11^2 26/17^2 38/25 83/55^2 98/65^2 125/83^2"),
    (23, 5, "3 8 11 15 45 51 68 71 99^2 107 117 123 132^2 176",
     "11/7 26/17 35/23 47/31 137/91 155/103 206/137 215/143 "
     "299/199^2 323/215 353/235 371/247 398/265^2 530/353"),
    (29, 5, "3^4 5^2 8^2 9 12 27^2 32^2 41^2",
     "11/7^4 17/11^2 26/17^2 29/19 38/25 83/55^2 98/65^2 125/83^2"),
    (31, 11, "3^6 5^3 8^3 9 12 20 27^3 32^3 41^3 54 72",
     "11/7^6 17/11^3 29/19 38/25 62/41 83/55^3 98/65^3 125/83^3 164/109 218/145"),
    (37, 5, "3^2 8^2 11^2 24 71^2 99^2 107^2 123^2 132^2",
     "11/7^2 26/17^2 35/23^2 74/49 215/143^2 299/199^2 323/215^2 "
     "371/247^2 398/265^2"),
    (41, 10, "3^6 5^3 8^3 9 12 27^3 32^3 41^3 54 72",
     "11/7^6 17/11^3 26/17^3 29/19 38/25 83/55^3 98/65^3 125/83^3 164/109 218/145"),
    (43, 11, "3^5 5^2 8^3 9 11 12 27^2 32^2 41^2 71 99 101 107 114 123 132 152",
     "11/7^5 17/11^2 26/17^3 29/19 35/23 38/25 83/55^2 98/65^2 125/87^2 "
     "215/143 299/199 305/203 323/215 344/229 371/247 398/265 458/305"),
    (47, 11, "3^6 5^3 8^3 9 12 15 20 27^3 32^3 41^3 54 72",
     "11/7^6 17/11^3 29/19 38/25 47/31 62/41 83/55^3 98/65^3 125/83^3 "
     "164/109 218/145"),
]


def generator(index):
    n = int(index)
    return Fraction(3 * n + 2, 2 * n + 1)


def factors(line, read_base):
    """Decode a^e as the e-th power of the whole base, including a fraction."""
    for token in line.split():
        base, _, exponent = token.partition("^")
        yield read_base(base) ** int(exponent or 1)


def replay():
    rows = []
    for q, k, symbolic, expanded in ROWS:
        expected = 2**k * q
        products = {
            "symbolic": prod(factors(symbolic, generator)),
            "expanded": prod(factors(expanded, Fraction)),
        }
        rows.append({
            "q": q,
            "k": k,
            "expected_product": expected,
            "printed_products": {name: str(value) for name, value in products.items()},
            "after_dividing_by_2_to_k": {
                name: str(value / 2**k) for name, value in products.items()
            },
            "mismatching_lines": [name for name, value in products.items() if value != expected],
        })
    return {"source": SOURCE, "table": 1, "printed_page": 102, "rows": rows}


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
