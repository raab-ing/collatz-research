#pragma once

#include <array>
#include <climits>
#include <cstdint>
#include <gmpxx.h>

namespace collatz {

static_assert(ULONG_MAX >= UINT64_MAX);
inline constexpr unsigned width = 40;

inline unsigned advance(mpz_class& x, unsigned count) {
    static const auto powers = [] {
        std::array<std::uint64_t, width + 1> values{1};
        for (unsigned i = 1; i <= width; ++i) {
            values[i] = 3 * values[i - 1];
        }
        return values;
    }();
    std::uint64_t low = mpz_get_ui(x.get_mpz_t()) & ((1ULL << count) - 1);
    unsigned odds = 0;
    for (unsigned i = 0; i < count; ++i) {
        if (low & 1) {
            low += (low >> 1) + 1;
            ++odds;
        } else {
            low >>= 1;
        }
    }
    x >>= count;
    x *= powers[odds];
    x += low;
    return odds;
}

inline mpz_class power3(unsigned odds) {
    mpz_class power;
    mpz_ui_pow_ui(power.get_mpz_t(), 3, odds);
    return power;
}

} // namespace collatz
