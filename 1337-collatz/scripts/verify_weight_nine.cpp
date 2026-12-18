// Independent single-step verification. Compile with -lgmpxx -lgmp -lcrypto.
#include <array>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>

#include <gmpxx.h>
#include <openssl/evp.h>

struct Level {
    unsigned long count = 0;
    unsigned max_steps = 0;
    unsigned ties = 0;
    mpz_class least = 0;
    EVP_MD_CTX *digest = EVP_MD_CTX_new();

    Level() {
        if (!digest || EVP_DigestInit_ex(digest, EVP_sha256(), nullptr) != 1)
            throw std::runtime_error("SHA-256 initialization failed");
    }
    ~Level() { EVP_MD_CTX_free(digest); }
};

std::array<Level, 10> levels;

unsigned first_descent(const mpz_class &start) {
    mpz_class x = start;
    for (unsigned j = 1; j <= 12000; ++j) {
        if (mpz_odd_p(x.get_mpz_t())) {
            mpz_mul_ui(x.get_mpz_t(), x.get_mpz_t(), 3);
            mpz_add_ui(x.get_mpz_t(), x.get_mpz_t(), 1);
        }
        mpz_fdiv_q_2exp(x.get_mpz_t(), x.get_mpz_t(), 1);
        if (x < start) return j;
    }
    throw std::runtime_error("Unresolved at cap: " + start.get_str());
}

void enumerate(const mpz_class &start, unsigned weight) {
    const unsigned time = first_descent(start);
    auto &level = levels[weight];
    ++level.count;
    if (time > level.max_steps) {
        level.max_steps = time;
        level.least = start;
        level.ties = 1;
    } else if (time == level.max_steps) {
        if (start < level.least) level.least = start;
        ++level.ties;
    }
    const auto row = start.get_str(16) + ":" + std::to_string(time) + "\n";
    if (EVP_DigestUpdate(level.digest, row.data(), row.size()) != 1)
        throw std::runtime_error("SHA-256 update failed");
    if (weight < 9) {
        for (auto bit = mpz_sizeinbase(start.get_mpz_t(), 2); bit < time; ++bit) {
            mpz_class child = start;
            mpz_setbit(child.get_mpz_t(), bit);
            enumerate(child, weight + 1);
        }
    }
}

int main() {
    enumerate(3, 2);
    for (unsigned w = 2; w <= 9; ++w) {
        const auto &level = levels[w];
        std::cout << w << ' ' << level.count << ' ' << level.max_steps << ' '
                  << level.ties << ' ' << level.least << ' ';
        unsigned char digest[EVP_MAX_MD_SIZE];
        unsigned size = 0;
        if (EVP_DigestFinal_ex(level.digest, digest, &size) != 1)
            throw std::runtime_error("SHA-256 finalization failed");
        for (unsigned j = 0; j < size; ++j)
            std::cout << std::hex << std::setfill('0') << std::setw(2)
                      << unsigned(digest[j]);
        std::cout << std::dec << '\n';
    }
}
