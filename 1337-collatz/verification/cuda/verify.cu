// SPDX-License-Identifier: GPL-3.0-only
// Exhaustive positive Collatz verification, adapted from Vigleik Angeltveit's
// 2026 algorithm and CUDA program (revision 414cf394). Modified December 2026.
// See README.md for the map, partition, and cutoff conventions.
#include <cuda_runtime.h>
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <utility>
#include <type_traits>
#include <stdexcept>
#include <vector>

using u32 = uint32_t;
using u64 = uint64_t;
using wide = unsigned __int128;
#ifndef VERIFY_BITS
#define VERIFY_BITS 50
#endif
// Split N starting bits into D host prefix bits, M middle bits and A high bits.
// P = D + M. The packed sieve looks K further shortcut steps ahead.
constexpr int N = VERIFY_BITS;
constexpr int A = 9, M = 13;
#ifdef LOOKAHEAD_BITS
constexpr int K = LOOKAHEAD_BITS;
#else
constexpr int K = N == 50 ? 29 : 27;
#endif
constexpr int D = N - A - M, P = N - A, block = 128;
constexpr int first_q = P * 306 / 485 + 1, rows = 16;
constexpr u32 period = 1u << K, words = period / 32, width = 1u << M;
constexpr int cap = N == 72 ? 131072 : 4096;
__host__ __device__ constexpr wide pow3(int e) {
    return e ? 3 * pow3(e - 1) : 1;
}
static_assert((N >= 40 && N <= 54) || N == 60 || N == 72);
static_assert(P <= 63 && D >= 12 && M >= 5 && M <= 16 && A >= 5 && A <= 12);
using Start = std::conditional_t<(N > 64), wide, u64>;
using PrefixValue = std::conditional_t<(pow3(D) * 2 >= (wide(1) << 64)), wide, u64>;
using LiftProduct = std::conditional_t<(pow3(D) * (width + 1) >= (wide(1) << 64)), wide, u64>;
static_assert(pow3(P) * ((1u << A) + 1) < (wide(1) << 120) && pow3(M) < (wide(1) << 32));
static_assert(K >= 12 && K <= 30);
void check(cudaError_t r) {
    if (r != cudaSuccess)
        throw std::runtime_error(cudaGetErrorString(r));
}
template <class T> T *allocate(size_t n) {
    T *p;
    check(cudaMalloc(&p, n * sizeof(T)));
    return p;
}
struct Seed {
    u64 base;
    PrefixValue value;
};
struct Suffix {
    u32 bits, value;
};
// run is Angeltveit's odd-even-even marker; evens is zero, odd, or positive even.
struct State {
    int q, run, evens;
};
constexpr int bins = 1024;
struct Result {
    u32 hash[bins];
    unsigned long long count;
    unsigned long long candidates[bins];
    Start high[cap];
};
using Groups = std::map<std::array<int, 3>, std::vector<Seed>>;
// A reverse path with c odd steps in ell total steps takes any compatible
// target m to a positive predecessor at most m * 2^ell / 3^c.
constexpr int L = 12;
static_assert(pow3(L) < (wide(1) << 20)); // Inverse words have length at most 19.
static_assert(L >= 1 && L <= 13 && first_q >= L);
constexpr int entries = (int(pow3(L + 1)) - 1) / 2;
int host_powers[L + 1];
std::vector<uint16_t> host_gain(entries);
__constant__ int ternary[L + 1];
__device__ uint16_t *inverse_gains;
void inverse_words(int k, int q, u64 x) {
    if (q > L)
        return;
    int gain = 485 * q - 306 * k;
    if (gain > 0) {
        if (u64(host_powers[q]) <= (u64(1) << k))
            throw std::logic_error("invalid initial predecessor ratio");
        int t = host_powers[q];
        int idx = (t - 1) / 2 + (x + t - 1) % t;
        host_gain[idx] = std::max<int>(host_gain[idx], gain);
    }
    if ((u64(1) << (k + 1)) >= pow3(L))
        return;
    for (int b = 0; b < 2; ++b) {
        u64 v = x + b * host_powers[q];
        bool odd = !(v & 1);
        inverse_words(k + 1, q + odd, odd ? 3 * (v >> 1) : (v >> 1) + 1);
    }
}
uint16_t *build_inverse() {
    for (int q = 0; q <= L; ++q)
        host_powers[q] = int(pow3(q));
    inverse_words(0, 0, 1);
    for (int q = 1; q <= L; ++q) {
        int t = host_powers[q], prev = t / 3;
        for (int r = 0; r < t; ++r) {
            auto &g = host_gain[(t - 1) / 2 + r];
            g = std::max(g, host_gain[(prev - 1) / 2 + r % prev]);
        }
    }
    // Validate the integer score used by this build against the guarded
    // multiplicative bound for every possible positive exponent difference.
    for (int s = 1; s <= P + K; ++s)
        for (int o = 0; 485 * o < 306 * s; ++o)
            if (1025 * pow3(o) > 1024 * (wide(1) << s))
                throw std::logic_error("inadequate descent margin");
    for (u32 n = 2; n < 131072; ++n) {
        u64 x = n;
        do {
            if (x > (UINT64_MAX - 1) / 3)
                throw std::overflow_error("small-start replay overflow");
            x = (x & 1) ? (3 * x + 1) / 2 : x / 2;
        } while (x >= n);
    }
    check(cudaMemcpyToSymbol(ternary, host_powers, sizeof(host_powers)));
    auto gains = allocate<uint16_t>(entries);
    check(cudaMemcpy(gains, host_gain.data(), entries * sizeof(uint16_t), cudaMemcpyHostToDevice));
    return gains;
}
int gain_at(PrefixValue x, int odds) {
    int t = host_powers[std::min(odds, L)];
    return host_gain[(t - 1) / 2 + (x + t - 1) % t];
}
bool live(int k, State s) {
    return 485 * s.q > 306 * k && !(s.evens == 2 && 306 * (k - 1) >= 485 * (s.q - 1));
}
// Work with x=T^k(n)+1. An even x encodes an odd ordinary input.
template <class T> bool advance(int k, State &s, T &x) {
    if (!(x & 1)) {
        s.run = (s.run | int(306 * (k + 1) >= 485 * s.q)) & ~2;
        ++s.q;
        s.evens = 0;
        x = 3 * (x >> 1);
    } else {
        if (s.run == 2)
            return false;
        s.run *= 2;
        s.evens = s.evens == 1 ? 2 : 1;
        x = (x >> 1) + 1;
    }
    return live(k + 1, s);
}
void prefixes(int k, Seed seed, State s, Groups &out) {
    if (!live(k, s) || 485 * s.q - 306 * k < gain_at(seed.value, s.q))
        return;
    if (k == D) {
        out[{s.q, s.run, s.evens}].push_back(seed);
        return;
    }
    for (int bit = 0; bit < 2; ++bit) {
        State child = s;
        PrefixValue x = seed.value + bit * PrefixValue(pow3(s.q));
        if (advance(k, child, x))
            prefixes(k + 1, {seed.base + (u64(bit) << k), x}, child, out);
    }
}
using Suffixes = std::array<std::vector<Suffix>, M + 1>;
Suffixes suffixes(State s) {
    Suffixes lists;
    for (u32 y = 0; y < width; ++y) {
        u64 x = y;
        State child = s;
        int j = 0;
        while (j < M && advance(D + j, child, x)) {
            if (485 * child.q - 306 * (D + j + 1) < gain_at(x, child.q - s.q))
                break;
            ++j;
        }
        if (j == M)
            lists[child.q - s.q].push_back({y, u32(x)});
    }
    return lists;
}

// Each low word determines the next K parities. Compute its minimum surviving
// sieve row once, then transpose those thresholds into 16 packed bitmaps.
__global__ void thresholds(uint8_t *level, const uint16_t *gains) {
    u32 index = blockIdx.x * blockDim.x + threadIdx.x;
    u32 y = (index * u32(pow3(first_q))) & (period - 1), parity = 0;
    u64 x = y;
    int u = 0, inverse_peak = 0;
#pragma unroll 1
    for (int i = 0; i < K; ++i) {
        if (x & 1)
            x = (x >> 1) + 1;
        else {
            x += x >> 1;
            parity |= 1u << i;
            ++u;
        }
        if ((i % 3 == 2 || i + 1 == K) && u > 0) {
            int t = ternary[min(u, L)];
            inverse_peak = max(inverse_peak,
                               306 * (i + 1) - 485 * u + int(gains[(t - 1) / 2 + (x + t - 1) % t]));
        }
    }
    int balance = 0, peak = 0, evens = 0;
    bool odd = false;
#pragma unroll 1
    for (int i = 0; i < K; ++i) {
        if (parity & (1u << i)) {
            int run = __ffs(~(parity >> i)) - 1;
            if (i + run + 2 <= K && ((parity >> (i + run)) & 3) == 0)
                peak = max(peak, balance + 306);
            balance -= 179;
            evens = 0;
            odd = true;
        } else {
            balance += 306;
            ++evens;
            if (odd && !(evens & 1))
                peak = max(peak, balance + 179);
        }
        peak = max(peak, balance);
    }
    peak = max(peak, inverse_peak);
    level[index] = max(0, (peak - (485 * first_q - 306 * P) + 484) / 485);
}
// Adjacent rows multiply the lookup stride by three modulo 2^K.
__global__ void pack(const uint8_t *level, uint8_t *next, u32 *table, int row) {
    u32 i = blockIdx.x * blockDim.x + threadIdx.x;
    u32 bits = __ballot_sync(0xffffffff, level[i] <= row);
    if (!(i & 31))
        table[row * words + i / 32] = bits;
    if (row + 1 < rows)
        next[i] = level[(3 * i) & (period - 1)];
}
u32 *build_table(uint16_t *gains) {
    auto level = allocate<uint8_t>(period);
    auto next = allocate<uint8_t>(period);
    auto table = allocate<u32>(size_t(rows) * words);
    thresholds<<<period / 256, 256>>>(level, gains);
    for (int r = 0; r < rows; ++r) {
        pack<<<period / 256, 256>>>(level, next, table, r);
        std::swap(level, next);
    }
    check(cudaGetLastError());
    check(cudaFree(level));
    check(cudaFree(next));
    check(cudaMemcpyToSymbol(inverse_gains, &gains, sizeof(gains)));
    return table;
}

constexpr int J = 16;
__device__ uint2 jumps[1u << J];
__global__ void build_jumps() {
    u32 y = blockIdx.x * blockDim.x + threadIdx.x;
    if (y >= (1u << J))
        return;
    u32 x = y, factor = 1;
    for (int j = 0; j < J; ++j) {
        if (x & 1)
            x = (x >> 1) + 1;
        else {
            x = 3 * (x >> 1);
            factor *= 3;
        }
    }
    jumps[y] = make_uint2(factor, x);
}
__device__ __noinline__ u64 reduce_wide(u64 base, wide x, Result *result) {
    while (x >> 64) {
        if (x >= (wide(1) << 100)) {
            auto slot = atomicAdd(&result->count, 1ull);
            if (slot < cap)
                result->high[slot] = base;
            return base;
        }
        uint2 a = __ldg(&jumps[u32(x) & ((1u << J) - 1)]);
        x = (x >> J) * a.x + a.y;
    }
    return u64(x);
}
__device__ __forceinline__ u32 jump_narrow(u64 base, wide initial, Result *result) {
    constexpr u64 safe = (~u64(0) - u64(pow3(J))) / u64(pow3(J)) * (u64(1) << J);
    u64 x = initial >> 64 ? reduce_wide(base, initial, result) : u64(initial);
    while (x > base) {
        uint2 a = __ldg(&jumps[u32(x) & ((1u << J) - 1)]);
        if (x >= safe) {
            wide next = wide(x >> J) * a.x + a.y;
            x = next >> 64 ? reduce_wide(base, next, result) : u64(next);
        } else
            x = (x >> J) * a.x + a.y;
    }
    return u32(x);
}

__device__ __forceinline__ u32 jump_walk(Start base, wide x, Result *result) {
    if constexpr (N <= 64)
        return jump_narrow(u64(base), x, result);
    const u64 base_hi = u64(base >> 32);
    const u32 base_lo = u32(base);
    for (;;) {
        u64 hi = u64(x >> 32);
        u32 lo = u32(x);
        if (!(x >> 96)) {
            // hi < 2^54 keeps a 16-step jump below 96 bits.
            while (hi < (u64(1) << 54)) {
                if (hi < base_hi || (hi == base_hi && lo <= base_lo))
                    return lo;
                uint2 a = __ldg(&jumps[lo & ((1u << J) - 1)]);
                u32 shifted = __funnelshift_r(lo, u32(hi), J);
                u64 bottom = u64(shifted) * a.x + a.y;
                hi = (hi >> J) * a.x + (bottom >> 32);
                lo = u32(bottom);
            }
            x = (wide(hi) << 32) | lo;
        }
        if (x >= (wide(1) << 100)) {
            auto slot = atomicAdd(&result->count, 1ull);
            if (slot < cap)
                result->high[slot] = base;
            return u32(base);
        }
        uint2 a = __ldg(&jumps[u32(x) & ((1u << J) - 1)]);
        x = (x >> J) * a.x + a.y;
    }
}

constexpr int modulus = int(pow3(L));
constexpr int pre_words = (modulus + (1 << A) + 31) / 32 + 1;
constexpr int early_bits = 6;
static_assert(early_bits >= 2 && early_bits <= D && early_bits <= 12);
constexpr u32 early_mask = (1u << early_bits) - 1;
constexpr u32 early_rows = 1u << (early_bits - 2);
static_assert(early_rows * u64(32 * pre_words) < UINT32_MAX);
__device__ u32 *preimage_bits;
__host__ __device__ constexpr u32 odd_inverse(u32 n) {
    u32 a = 1;
    for (int j = 0; j < 5; ++j)
        a *= 2 - n * a;
    return a;
}
__global__ void build_preimage_bits(u32 *bits, const uint16_t *gains) {
    u32 i = blockIdx.x * blockDim.x + threadIdx.x;
    u32 r = 4 * blockIdx.y + 3;
    constexpr u32 step = (u64(1) << P) % modulus;
    u32 residue = (u64(i) * step) % modulus;
    bool survives = !gains[(modulus - 1) / 2 + residue];
    // Choose the common representative of the binary and ternary classes.
    u64 x = u64(residue) + u64(modulus) * (((r - residue) * odd_inverse(modulus)) & early_mask) + 1;
    int q = 0;
    for (int k = 1; survives && k <= early_bits; ++k) {
        if (x & 1)
            x = (x >> 1) + 1;
        else {
            x = 3 * (x >> 1);
            ++q;
        }
        u32 m = (x - 1) % modulus;
        survives = 485 * q - 306 * k >= gains[(modulus - 1) / 2 + m];
    }
    u32 mask = __ballot_sync(0xffffffff, survives);
    if (!(i & 31) && i / 32 < pre_words)
        bits[blockIdx.y * pre_words + i / 32] = mask;
}
u32 *initial_preimage_mask(const uint16_t *gains) {
    // Ratios are compared with a margin for the additive terms of the
    // shortcut map, including witnesses with more odd steps than the prefix.
    for (int s = -19; s <= early_bits; ++s)
        for (int o = -L; o <= early_bits; ++o)
            if (485 * o < 306 * s && 1025 * pow3(std::max(o, 0)) * (wide(1) << std::max(-s, 0)) >
                                         1024 * pow3(std::max(-o, 0)) * (wide(1) << std::max(s, 0)))
                throw std::logic_error("inadequate early descent margin");
    auto bits = allocate<u32>(size_t(early_rows) * pre_words);
    dim3 grid((pre_words * 32 + 255) / 256, early_rows);
    build_preimage_bits<<<grid, 256>>>(bits, gains);
    check(cudaGetLastError());
    check(cudaMemcpyToSymbol(preimage_bits, &bits, sizeof(bits)));
    return bits;
}
__host__ __device__ constexpr u32 inv2p() {
    u64 x = 1;
    for (int k = 0; k < P; ++k)
        x = (x + (x % 2) * modulus) / 2;
    return x;
}
struct Params {
    PrefixValue first_power;
    u64 middle_power, last_power_lo, last_power_hi;
    u32 middle_inverse, last_inverse;
    int row;
};
template <bool small>
__global__ void verify(const Seed *seeds, const Suffix *suffix, u32 count, u32 reciprocal,
                       u32 pairs, const u32 *table, Params p, Result *result) {
    constexpr int mask_words = 1 << (A - 5);
    static_assert(mask_words <= block);
    constexpr int groups = block / mask_words;
    __shared__ u64 bases[groups], values_lo[groups], values_hi[groups];
    __shared__ u32 offsets[block / 32];
    // Four of every nine high lifts have smaller predecessors at the start.
    // 2, 5, 8 mod 9 have (2n-1)/3; 4 mod 9 has (8n-5)/9.
    constexpr int max_jobs = groups * 5 * (((1u << A) + 8) / 9);
    __shared__ uint16_t jobs[max_jobs];
    u32 t = threadIdx.x, w = t % mask_words, group = t / mask_words;
    __shared__ u32 positions[groups], residues[groups];
    u32 pair = blockIdx.x * groups + t;
    // Calculate each affine pair once, then share it across its high-lift masks.
    if (t < groups && pair < pairs) {
        // The reciprocal quotient underestimates by at most one for a 32-bit pair index.
        u32 i = __umulhi(pair, reciprocal), remainder = pair - i * count;
        if (remainder >= count) {
            ++i;
            remainder -= count;
        }
        Suffix s = suffix[remainder];
        Seed seed = seeds[i];
        u32 lift = ((s.bits - u32(seed.value)) * p.middle_inverse) & (width - 1);
        u64 low = seed.base + (u64(lift) << D);
        PrefixValue high = (seed.value + LiftProduct(p.first_power) * lift) >> M;
        wide value =
            small ? wide(high * p.middle_power + s.value) : wide(high) * p.middle_power + s.value;
        bases[t] = low;
        values_lo[t] = u64(value);
        values_hi[t] = u64(value >> 64);
        u32 m = u64(value) % modulus;
        if constexpr (!small) {
            constexpr u32 high_residue = (wide(1) << 64) % modulus;
            m = (u64(m) + u64(value >> 64) * high_residue) % modulus;
        }
        bool covered = 485 * (p.row + first_q) - 306 * P <
                       inverse_gains[(modulus - 1) / 2 + (m ? m - 1 : modulus - 1)];
        residues[t] = covered ? UINT32_MAX
                              : u32((low % modulus) * u64(inv2p()) % modulus) +
                                    ((u32(low) & early_mask) >> 2) * (32 * pre_words);
        positions[t] = (u32(value) * p.last_inverse) & (period - 1);
    }
    __syncthreads();
    u32 mask = 0;
    if (blockIdx.x * groups + group < pairs && residues[group] != UINT32_MAX) {
        u32 residue = residues[group];
        u32 wi = residue / 32 + w;
        mask = __funnelshift_r(preimage_bits[wi], preimage_bits[wi + 1], residue % 32);
        if (p.row < rows) {
            u32 pos = positions[group], off = ((pos >> 5) + w) & (words - 1);
            const u32 *row = table + size_t(p.row) * words;
            mask &= __funnelshift_r(row[off], row[(off + 1) & (words - 1)], pos & 31);
        }
    }
    // Pack the surviving (prefix, high lift) pairs into a block-local queue.
    // Every thread can then pick up a trajectory, including lanes with an empty mask.
    int cnt = __popc(mask), sum = cnt;
    for (int d = 1; d < 32; d *= 2) {
        int x = __shfl_up_sync(0xffffffff, sum, d);
        if ((t & 31) >= d)
            sum += x;
    }
    if ((t & 31) == 31)
        offsets[t / 32] = sum;
    __syncthreads();
    int offset = sum - cnt, total = 0;
#pragma unroll
    for (int i = 0; i < block / 32; ++i) {
        if (i < int(t / 32))
            offset += offsets[i];
        total += offsets[i];
    }
    if (!total)
        return;
    if (!t)
        atomicAdd(&result->candidates[blockIdx.x % bins], (unsigned long long)total);
    while (mask) {
        jobs[offset++] = 32 * t + __ffs(mask) - 1;
        mask &= mask - 1;
    }
    __syncthreads();
    u32 hash = 0;
    wide stride = (wide(p.last_power_hi) << 64) | p.last_power_lo;
    for (int i = t; i < total; i += block) {
        u32 job = jobs[i], src = job >> A, a = job & ((1u << A) - 1);
        Start base = bases[src] + (Start(a) << P);
        wide value = values_lo[src];
        if constexpr (!small)
            value |= wide(values_hi[src]) << 64;
        wide initial = small ? wide(u64(value) + p.last_power_lo * a) : value + stride * a;
        hash ^= jump_walk(base, initial, result);
    }
    for (int d = 16; d; d >>= 1)
        hash ^= __shfl_xor_sync(0xffffffff, hash, d);
    if (!(threadIdx.x & 31) && hash)
        atomicXor(&result->hash[blockIdx.x % bins], hash);
}

u32 inverse3(int q) {
    u32 value = 1;
    for (int i = 0; i < q; ++i)
        value *= 0xaaaaaaabu;
    return value;
}
void replay(Start n) {
    mpz_class limit;
    mpz_import(limit.get_mpz_t(), 1, 1, sizeof(n), 0, 0, &n);
    mpz_class x(limit);
    do {
        if (mpz_odd_p(x.get_mpz_t())) {
            x *= 3;
            ++x;
        }
        x >>= 1;
    } while (x >= limit);
}
struct Totals {
    u64 candidates = 0, replays = 0;
    u32 checksum = 0;
    void include(const Totals &other) {
        candidates += other.candidates;
        replays += other.replays;
        checksum ^= other.checksum;
    }
};
Totals run(const u32 *table, int k, Seed seed, State state) {
    Groups groups;
    prefixes(k, seed, state, groups);
    auto device_result = allocate<Result>(1);
    check(cudaMemset(device_result, 0, sizeof(Result)));
    for (const auto &entry : groups) {
        auto [q, odd_run, evens] = entry.first;
        const auto &host = entry.second;
        auto device = allocate<Seed>(host.size());
        check(cudaMemcpy(device, host.data(), host.size() * sizeof(Seed), cudaMemcpyHostToDevice));
        auto lists = suffixes({q, odd_run, evens});
        for (int j = 0; j <= M; ++j) {
            const auto &list = lists[j];
            if (list.empty())
                continue;
            auto suffix = allocate<Suffix>(list.size());
            check(cudaMemcpy(suffix, list.data(), list.size() * sizeof(Suffix),
                             cudaMemcpyHostToDevice));
            wide power = pow3(q + j);
            Params p{PrefixValue(pow3(q)), u64(pow3(j)),    u64(power),     u64(power >> 64),
                     inverse3(q),          inverse3(q + j), q + j - first_q};
            size_t chunk = (1ul << 30) / list.size();
            for (size_t offset = 0; offset < host.size(); offset += chunk) {
                u32 jobs = std::min(host.size() - offset, chunk) * list.size();
                u32 blocks = (u64(jobs) * (1u << (A - 5)) + block - 1) / block;
                u32 inv = UINT32_MAX / u32(list.size());
                if (power * ((1u << A) + 1) < (wide(1) << 64))
                    verify<true><<<blocks, block>>>(device + offset, suffix, list.size(), inv, jobs,
                                                    table, p, device_result);
                else
                    verify<false><<<blocks, block>>>(device + offset, suffix, list.size(), inv,
                                                     jobs, table, p, device_result);
                check(cudaGetLastError());
            }
            check(cudaFree(suffix));
        }
        check(cudaFree(device));
    }
    Result answer;
    check(cudaMemcpy(&answer, device_result, sizeof(answer), cudaMemcpyDeviceToHost));
    check(cudaFree(device_result));
    if (answer.count > cap)
        throw std::runtime_error("high-orbit buffer full");
    for (u32 i = 0; i < answer.count; ++i)
        replay(answer.high[i]);
    Totals tally;
    tally.replays = answer.count;
    for (int i = 0; i < bins; ++i) {
        tally.checksum ^= answer.hash[i];
        tally.candidates += answer.candidates[i];
    }
    return tally;
}
#include "audit.hpp"

Totals case_file(const char *path, const u32 *table) {
    std::ifstream input(path);
    if (!input)
        throw std::runtime_error("cannot open case file");
    Totals total;
    std::string line;
    int rows_read = 0;
    while (std::getline(input, line)) {
        std::istringstream fields(line);
        u64 base;
        std::string endpoint_text;
        int k, q, marker, evens;
        std::string extra;
        if (!(fields >> base >> k >> q >> endpoint_text >> marker >> evens) || fields >> extra ||
            k < 2 || k > D || base >= (u64(1) << k) || (base & 3) != 3)
            throw std::runtime_error("invalid case row");
        wide endpoint = 0;
        for (char c : endpoint_text) {
            if (c < '0' || c > '9' || endpoint > (~wide(0) - (c - '0')) / 10)
                throw std::runtime_error("invalid case endpoint");
            endpoint = endpoint * 10 + (c - '0');
        }
        State state{2, 1, 0};
        PrefixValue x = (PrefixValue(base >> 2) * 9) + 9;
        bool covered = false;
        for (int j = 2; j < k; ++j) {
            covered |= 485 * state.q - 306 * j < gain_at(x, state.q);
            if (!advance(j, state, x))
                throw std::runtime_error("case pruned by the source sieve");
        }
        if (evens < 0 || state.q != q || x != endpoint || state.run != marker ||
            state.evens != (evens == 0 ? 0 : 2 - evens % 2))
            throw std::runtime_error("case state mismatch");
        const auto t = covered ? Totals{} : run(table, k, {base, x}, state);
        printf("case %d candidates %llu checksum %08X\n", rows_read++,
               (unsigned long long)t.candidates, t.checksum);
        total.include(t);
    }
    if (!rows_read || !input.eof())
        throw std::runtime_error("unreadable or empty case file");
    return total;
}
int main(int argc, char **argv) {
    try {
        const bool audit = argc == 2 && std::string(argv[1]) == "--audit";
        const bool partial = argc == 3 && std::string(argv[1]) == "--cases";
        if (N > 54 && !audit && !partial)
            throw std::runtime_error("experimental width requires --cases FILE or --audit");
        if (argc != 1 && !audit && !partial)
            throw std::runtime_error("usage: verify [--audit | --cases FILE]");
        auto start = std::chrono::steady_clock::now();
        build_jumps<<<((1 << J) + 255) / 256, 256>>>();
        check(cudaGetLastError());
        auto gains = build_inverse();
        u32 *table = build_table(gains);
        auto preimage = initial_preimage_mask(gains);
        if (audit) {
            audit_preimage_mask(preimage);
            audit_computation(table);
        } else {
            const auto t = partial ? case_file(argv[2], table) : run(table, 2, {3, 9}, {2, 1, 0});
            check(cudaDeviceSynchronize());
            printf("scope %s bits %d candidates %llu checksum %08X gmp_replays %llu\n",
                   partial ? "selected_cases" : "all_positive_below_bound", N,
                   (unsigned long long)t.candidates, t.checksum, (unsigned long long)t.replays);
        }
        check(cudaFree(table));
        check(cudaFree(preimage));
        check(cudaFree(gains));
        double seconds =
            std::chrono::duration<double>(std::chrono::steady_clock::now() - start).count();
        printf("seconds %.6f\n", seconds);
    } catch (const std::exception &e) {
        std::cerr << e.what() << "\n";
        return 1;
    }
}
