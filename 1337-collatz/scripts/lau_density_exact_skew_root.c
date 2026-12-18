/* Optional GMP backend for the directed geometric knot replay. */
#include <gmp.h>

int exact_skew_root(const char *lo, const char *hi, unsigned long a,
                    unsigned long b, char *out, unsigned long capacity) {
    mpz_t l, h, p, q, rad, z;
    int status = 1;
    mpz_inits(l, h, p, q, rad, z, NULL);
    if (!b || a > b || mpz_set_str(l, lo, 10) || mpz_set_str(h, hi, 10) ||
        mpz_sgn(l) <= 0 || mpz_sgn(h) <= 0)
        goto finish;
    mpz_pow_ui(p, l, b-a);
    mpz_pow_ui(q, h, a);
    mpz_mul(rad, p, q);
    mpz_root(z, rad, b);
    mpz_pow_ui(p, z, b);
    mpz_add_ui(q, z, 1);
    mpz_pow_ui(q, q, b);
    if (mpz_cmp(p, rad) > 0 || mpz_cmp(q, rad) <= 0 ||
        mpz_sizeinbase(z, 10) + 2 > capacity)
        goto finish;
    mpz_get_str(out, 10, z);
    status = 0;
finish:
    mpz_clears(l, h, p, q, rad, z, NULL);
    return status;
}
