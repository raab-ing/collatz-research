#include <iostream>
#include <vector>
#include <thread>
#include <atomic>
#include <cstdint>
#include <cmath>
#include <string>
#include <algorithm>

using u128 = unsigned __int128;

static std::string to_string_u128(u128 x) {
    if (x == 0) return "0";
    std::string s;
    while (x) {
        s.push_back(char('0' + x % 10));
        x /= 10;
    }
    std::reverse(s.begin(), s.end());
    return s;
}

struct Result {
    uint64_t hits = 0;
    bool found = false;
    uint64_t first_seed = 0;
    u128 first_endpoint = 0;
    bool overflow = false;
};

static Result scan_range(int target, int k, const std::vector<int>& bl, uint64_t lo, uint64_t hi) {
    Result r;
    for (uint64_t seed = lo; seed <= hi; seed += 2) {
        u128 v = seed;
        int weight = 0;
        bool possible = true;
        for (int t = 0; t < k; ++t) {
            bool bit = (v & 1) != 0;
            weight += bit;
            int pl = t + 1;
            if (weight > target || weight + (k - pl) < target || (pl < k && bl[weight] <= pl)) {
                possible = false;
                break;
            }
            if (bit) {
                if (v > (~u128(0) - 1) / 3) {
                    r.overflow = true;
                    return r;
                }
                v = (3 * v + 1) / 2;
            } else {
                v /= 2;
            }
        }
        if (possible && weight == target && bl[weight] <= k) {
            ++r.hits;
            if (!r.found) {
                r.found = true;
                r.first_seed = seed;
                r.first_endpoint = v;
            }
        }
        if (seed + 2 < seed) break;
    }
    return r;
}

int main(int argc, char** argv) {
    if (argc != 3 && argc != 4) {
        std::cerr << "usage: cst_seed_scan128 N SCANLIMIT [THREADS]\n";
        return 2;
    }
    int n = std::atoi(argv[1]);
    uint64_t limit = std::stoull(argv[2]);
    int target = n + 1;
    // bit_length(3^w), exact at these sizes through correctly rounded long double.
    std::vector<int> bl(target + 2);
    for (int w = 0; w <= target + 1; ++w) {
        bl[w] = (int)std::floor((long double)w * std::log2((long double)3.0)) + 1;
    }
    int k = bl[target];  // sigma(n): the least integer with 2^k > 3^(n+1).
    unsigned threads = argc == 4 ? (unsigned)std::atoi(argv[3]) : std::thread::hardware_concurrency();
    if (!threads) threads = 1;

    uint64_t odd_count = (limit + 1) / 2;
    std::vector<std::thread> workers;
    std::vector<Result> results(threads);
    uint64_t blocks = threads * 8;
    uint64_t per = (odd_count + blocks - 1) / blocks;
    for (unsigned ti = 0; ti < threads; ++ti) {
        workers.emplace_back([&, ti, per, blocks, target, k]() {
            Result acc;
            for (uint64_t b = ti; b < blocks; b += threads) {
                uint64_t idx0 = b * per;
                if (idx0 >= odd_count) break;
                uint64_t idx1 = std::min(odd_count, (b + 1) * per) - 1;
                uint64_t lo = 2 * idx0 + 1, hi = 2 * idx1 + 1;
                Result part = scan_range(target, k, bl, lo, hi);
                acc.hits += part.hits;
                if (part.overflow) acc.overflow = true;
                if (part.found && (!acc.found || part.first_seed < acc.first_seed)) {
                    acc.found = true;
                    acc.first_seed = part.first_seed;
                    acc.first_endpoint = part.first_endpoint;
                }
            }
            results[ti] = acc;
        });
    }
    for (auto& th : workers) th.join();
    Result total;
    for (const auto& r : results) {
        total.hits += r.hits;
        total.overflow = total.overflow || r.overflow;
        if (r.found && (!total.found || r.first_seed < total.first_seed)) {
            total.found = true;
            total.first_seed = r.first_seed;
            total.first_endpoint = r.first_endpoint;
        }
    }
    std::cout << "n " << n << " length " << k << " limit " << limit
              << " hits " << total.hits << " first_found " << total.found;
    if (total.found) {
        std::cout << " first_seed " << total.first_seed
                  << " endpoint " << to_string_u128(total.first_endpoint);
    }
    std::cout << " overflow " << total.overflow << " threads " << threads << "\n";
    return total.overflow ? 3 : 0;
}
