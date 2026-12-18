#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;
using i128 = __int128_t;

static int target_n;
static int sig;
static int max_weight;
static u64 modulus, power3n, gap, inverse_power3, sigma_mask;
static u64 count_nodes=0, descent_nodes=0, fixed_nodes=0, ascent_nodes=0;
static long double max_s_over_modulus=0.0L, max_threshold_ratio=0.0L;
static long double max_normalized_defect=-1.0L, min_normalized_margin=1.0L;
static i128 worst_difference=0;
static std::vector<int> kappas;
static std::vector<u64> pow3;
static std::vector<int> current_positions;
static std::vector<int> best_margin_positions;
static u64 min_x=0, min_x_memory_num=0;
static long double max_memory=0.0L, min_x_over_memory=1.0e100L;
static std::vector<int> min_x_positions;

static u64 mod_inverse_power_of_two(u64 a) {
    // Newton iteration modulo 2^64; valid for odd a. Masking afterwards gives
    // the inverse modulo any smaller power of two.
    u64 x = 1;
    for (int i = 0; i < 6; ++i) x *= (2 - a * x);
    return x;
}

static inline void process_node(u64 S) {
    ++count_nodes;
    u64 x = (u64)(((u128)(modulus - inverse_power3) * S) & sigma_mask);
    // modulus-inverse_power3 is congruent to -inverse_power3 modulo 2^sigma.
    if (x == 0) x = modulus;
    u64 y = (u64)(((u128)power3n * x + S) >> sig);
    i128 diff = (i128)y - (i128)x;
    if (diff < 0) ++descent_nodes;
    else if (diff == 0) ++fixed_nodes;
    else {
        ++ascent_nodes;
        if (diff > worst_difference) worst_difference = diff;
    }
    long double memory = (long double)S / (long double)power3n;
    long double xom = (long double)x / memory;
    if (min_x == 0 || x < min_x) {
        min_x = x;
        min_x_memory_num = S;
        min_x_positions.assign(current_positions.begin(), current_positions.begin() + target_n + 1);
    }
    if (memory > max_memory) max_memory = memory;
    if (xom < min_x_over_memory) min_x_over_memory = xom;
    long double sr = (long double)S / (long double)modulus;
    long double tr = (long double)S / ((long double)gap * (long double)modulus);
    long double nd = (long double)diff / (long double)gap;
    long double margin = -(long double)diff / (long double)gap;
    if (sr > max_s_over_modulus) max_s_over_modulus = sr;
    if (tr > max_threshold_ratio) max_threshold_ratio = tr;
    if (nd > max_normalized_defect) max_normalized_defect = nd;
    if (margin < min_normalized_margin) {
        min_normalized_margin = margin;
        best_margin_positions.assign(current_positions.begin(), current_positions.begin() + target_n + 1);
    }
}

static void dfs(int weight, int last, u64 S) {
    if (weight == target_n) {
        process_node(S);
        return;
    }
    int upper = kappas[weight + 1];
    for (int j = last + 1; j <= upper; ++j) {
        current_positions[weight + 1] = j;
        dfs(weight + 1, j, 3 * S + (1ULL << j));
    }
}

int main(int argc, char** argv) {
    if (argc != 2) {
        std::cerr << "usage: cst_fast N\n";
        return 2;
    }
    target_n = std::atoi(argv[1]);
    if (target_n < 1 || target_n > 30) {
        std::cerr << "N must be in [1,30] for the uint64 implementation\n";
        return 2;
    }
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
    modulus = 1ULL << sig;
    power3n = pow3[target_n + 1];
    gap = modulus - power3n;
    inverse_power3 = mod_inverse_power_of_two(power3n) & (modulus - 1);
    sigma_mask = modulus - 1;

    auto started = std::chrono::steady_clock::now();
    // Root for A_1: positions (0,1), additive sum 3*1+2=5.
    current_positions.assign(target_n + 1, 0);
    if (target_n >= 1) current_positions[1] = 1;
    if (target_n == 1) process_node(5);
    else dfs(1, 1, 5);
    auto finished = std::chrono::steady_clock::now();
    double elapsed = std::chrono::duration<double>(finished-started).count();

    std::cout << "{\n";
    std::cout << "  \"n\": " << target_n << ",\n";
    std::cout << "  \"sigma\": " << sig << ",\n";
    std::cout << "  \"count\": " << count_nodes << ",\n";
    std::cout << "  \"descent_count\": " << descent_nodes << ",\n";
    std::cout << "  \"fixed_count\": " << fixed_nodes << ",\n";
    std::cout << "  \"ascent_count\": " << ascent_nodes << ",\n";
    std::cout << "  \"gap\": " << gap << ",\n";
    std::cout << "  \"min_x\": " << min_x << "," << std::endl;
    std::cout << "  \"max_memory\": " << max_memory << "," << std::endl;
    std::cout << "  \"min_x_over_memory\": " << min_x_over_memory << "," << std::endl;
    std::cout << "  \"min_x_positions\": [";
    for (int i = 0; i <= target_n; ++i) {
        if (i) std::cout << ",";
        std::cout << min_x_positions[i];
    }
    std::cout << "]," << std::endl;
    std::cout.precision(17);
    std::cout << "  \"max_s_over_modulus\": " << max_s_over_modulus << ",\n";
    std::cout << "  \"max_threshold_ratio\": " << max_threshold_ratio << ",\n";
    std::cout << "  \"max_normalized_defect\": " << max_normalized_defect << ",\n";
    std::cout << "  \"min_normalized_margin\": " << min_normalized_margin << ",\n";
    std::cout << "  \"worst_difference\": " << (long double)worst_difference << ",\n";
    std::cout << "  \"best_margin_positions\": [";
    for (int i = 0; i <= target_n; ++i) {
        if (i) std::cout << ",";
        std::cout << best_margin_positions[i];
    }
    std::cout << "],\n";
    std::cout << "  \"elapsed_seconds\": " << elapsed << "\n";
    std::cout << "}\n";
}
