// Track min realizer x, max additive sum S (=> maxB=maxS/D), and min margin x*D/S.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;

static int target_n;
static int sig;
static int max_weight;
static u64 modulus, power3n, gap, inv3, sigma_mask;
static u64 count_nodes = 0;
static u64 min_x = ~0ULL, max_S = 0;
static long double min_margin = 1e30L;   // min x*D/S  (descent iff >1)
static u64 min_margin_x = 0; static u64 min_margin_S = 0;
static u64 min_x_at_maxS_x = 0;          // x of the max-S class
static std::vector<int> kappas;
static std::vector<u64> pow3;
static std::vector<int> curpos;

static u64 modinv_pow2(u64 a) {
    u64 x = 1;
    for (int i = 0; i < 6; ++i) x *= (2 - a * x);
    return x;
}

static inline void process_node(u64 S) {
    ++count_nodes;
    u64 x = (u64)(((u128)(modulus - inv3) * S) & sigma_mask);
    if (x == 0) x = modulus;
    if (x < min_x) min_x = x;
    if (S > max_S) { max_S = S; min_x_at_maxS_x = x; }
    long double marg = (long double)x * (long double)gap / (long double)S; // x*D/S
    if (marg < min_margin) { min_margin = marg; min_margin_x = x; min_margin_S = S; }
}

static void dfs(int weight, int last, u64 S) {
    if (weight == target_n) { process_node(S); return; }
    int upper = kappas[weight + 1];
    for (int j = last + 1; j <= upper; ++j) {
        curpos[weight + 1] = j;
        dfs(weight + 1, j, 3 * S + (1ULL << j));
    }
}

int main(int argc, char** argv) {
    if (argc != 2) { std::cerr << "usage: cst_minmax N\n"; return 2; }
    target_n = std::atoi(argv[1]);
    if (target_n < 1 || target_n > 40) { std::cerr << "N in [1,40]\n"; return 2; }
    max_weight = target_n + 1;
    kappas.assign(max_weight + 2, 0);
    pow3.assign(max_weight + 2, 1);
    for (int i = 1; i <= max_weight + 1; ++i) pow3[i] = pow3[i-1] * 3;
    for (int i = 1; i <= max_weight + 1; ++i) {
        int k = (int)(i * 1.5849625007211562L) + 2;
        while ((u128(1) << k) >= (u128)pow3[i]) --k;
        while ((u128(1) << (k+1)) < (u128)pow3[i]) ++k;
        kappas[i] = k;
    }
    sig = kappas[target_n + 1] + 1;
    if (sig >= 63) { std::cerr << "sigma too large for u64\n"; return 2; }
    modulus = 1ULL << sig;
    power3n = pow3[target_n + 1];
    gap = modulus - power3n;
    inv3 = modinv_pow2(power3n) & (modulus - 1);
    sigma_mask = modulus - 1;

    auto t0 = std::chrono::steady_clock::now();
    curpos.assign(target_n + 1, 0);
    if (target_n >= 1) curpos[1] = 1;
    if (target_n == 1) process_node(5); else dfs(1, 1, 5);
    auto t1 = std::chrono::steady_clock::now();
    double el = std::chrono::duration<double>(t1-t0).count();

    long double maxB = (long double)max_S / (long double)gap;
    std::cout.precision(17);
    std::cout << "{\n"
        << "  \"n\": " << target_n << ",\n"
        << "  \"count\": " << count_nodes << ",\n"
        << "  \"sigma\": " << sig << ",\n"
        << "  \"gap\": " << gap << ",\n"
        << "  \"min_x\": " << min_x << ",\n"
        << "  \"max_S\": " << max_S << ",\n"
        << "  \"maxB\": " << maxB << ",\n"
        << "  \"minx_over_maxB\": " << ((long double)min_x / maxB) << ",\n"
        << "  \"min_margin_xDoverS\": " << min_margin << ",\n"
        << "  \"min_margin_x\": " << min_margin_x << ",\n"
        << "  \"min_margin_S\": " << min_margin_S << ",\n"
        << "  \"x_at_maxS\": " << min_x_at_maxS_x << ",\n"
        << "  \"elapsed\": " << el << "\n"
        << "}\n";
    return 0;
}
