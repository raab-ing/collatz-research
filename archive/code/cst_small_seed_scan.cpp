#include <iostream>
#include <vector>
#include <cstdint>
#include <boost/multiprecision/cpp_int.hpp>

using boost::multiprecision::cpp_int;

static cpp_int step(cpp_int v) {
    if ((v & 1) == 0) return v / 2;
    return (3 * v + 1) / 2;
}

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "usage: cst_small_seed_scan N SCANLIMIT\n";
        return 2;
    }
    int n = std::atoi(argv[1]);
    uint64_t scanlimit = std::stoull(argv[2]);
    int weight_target = n + 1;
    std::vector<cpp_int> p3(weight_target + 2);
    p3[0] = 1;
    for (int i = 1; i <= weight_target + 1; ++i) p3[i] = p3[i - 1] * 3;
    int k = (int)boost::multiprecision::msb(p3[weight_target]) + 2;
    // sigma(n)=floor((n+1)log2 3)+2 = bit_length(3^(n+1))+1.
    k = (int)boost::multiprecision::msb(p3[weight_target]) + 2;

    uint64_t hits = 0;
    bool first_found = false;
    for (uint64_t seed = 1; seed <= scanlimit; seed += 2) {
        cpp_int v = seed;
        int weight = 0;
        bool possible = true;
        for (int t = 0; t < k; ++t) {
            bool bit = (v & 1) != 0;
            weight += bit;
            int prefix_length = t + 1;
            if (weight > weight_target || weight + (k - prefix_length) < weight_target) {
                possible = false;
                break;
            }
            cpp_int pow2 = cpp_int(1) << prefix_length;
            if (prefix_length < k && p3[weight] < pow2) {
                possible = false;
                break;
            }
            v = step(v);
        }
        if (!possible || weight != weight_target || p3[weight] >= (cpp_int(1) << k)) continue;
        ++hits;
        if (!first_found) {
            first_found = true;
            std::cout << "n " << n << " length " << k << " first_seed " << seed
                      << " endpoint " << v << " scanlimit " << scanlimit << "\n";
        }
    }
    std::cout << "n " << n << " hits " << hits << " first_found " << first_found << "\n";
}
