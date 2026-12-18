// SPDX-License-Identifier: GPL-3.0-only
// Host replay. The inverse recurrence starts from targets rather than forward
// parity words. The slice replay visits each lift directly, without GPU tables.
void audit_inverse() {
    std::vector<uint16_t> prev(entries), next(entries);
    for (int k = 1; (1u << k) < pow3(L); ++k) {
        for (int c = 1; c <= L; ++c) {
            int mod = host_powers[c], off = (mod - 1) / 2;
            for (int m = 0; m < mod; ++m) {
                int gain = std::max(0, int(prev[off + (2 * m) % mod]) - 306);
                if (m % 3 == 2) {
                    int lower = mod / 3;
                    gain = std::max(gain, 179 + prev[(lower - 1) / 2 + ((2 * m - 1) / 3) % lower]);
                }
                next[off + m] = gain;
            }
        }
        prev.swap(next);
    }
    if (prev != host_gain)
        throw std::logic_error("inverse table disagrees with reverse recurrence");
    printf("inverse entries %d agree\n", entries);
}
wide scalar_step(wide x) {
    return (x & 1) ? (x + 1) / 2 : 3 * (x / 2);
}
int scalar_gain(wide x, int odds) {
    int modulus = host_powers[std::min(odds, L)];
    return host_gain[(modulus - 1) / 2 + int((x + modulus - 1) % modulus)];
}
bool scalar_lookahead(wide x, int q) {
    if (q - first_q >= rows)
        return true;
    const int limit = 485 * q - 306 * P;
    bool parity[K];
    int local_q = 0;
    for (int j = 0; j < K; ++j) {
        parity[j] = !(x & 1);
        local_q += parity[j];
        x = scalar_step(x);
        if ((j % 3 == 2 || j + 1 == K) && local_q &&
            306 * (j + 1) - 485 * local_q + scalar_gain(x, local_q) > limit)
            return false;
    }
    int balance = 0, evens = 0;
    bool saw_odd = false;
    for (int j = 0; j < K; ++j) {
        if (parity[j]) {
            int end = j;
            while (end < K && parity[end])
                ++end;
            if (end + 1 < K && !parity[end + 1] && balance + 306 > limit)
                return false;
            balance -= 179;
            evens = 0;
            saw_odd = true;
        } else {
            balance += 306;
            ++evens;
            if (saw_odd && evens % 2 == 0 && balance + 179 > limit)
                return false;
        }
        if (balance > limit)
            return false;
    }
    return true;
}
Totals scalar_slice(Seed seed, State start) {
    Totals tally;
    for (Start n = seed.base; n < (Start(1) << N); n += u64(1) << D) {
        if (host_gain[(modulus - 1) / 2 + n % modulus])
            continue;
        // Generate the actual shortcut orbit from the start; no affine prefix
        // interpolation, bitmaps, launches, or packed work queues enter this path.
        wide x = wide(n) + 1;
        int seen = 0;
        bool early = false;
        for (int j = 0; j < D; ++j) {
            seen += !(x & 1);
            x = scalar_step(x);
            if (j < early_bits && 485 * seen - 306 * (j + 1) < scalar_gain(x, L))
                early = true;
        }
        if (early)
            continue;
        int q = start.q, marker = start.run, evens = start.evens;
        bool skip = false;
        for (int j = D; j < P; ++j) {
            if (!(x & 1)) {
                marker = (marker | int(306 * (j + 1) >= 485 * q)) & ~2;
                ++q;
                evens = 0;
            } else {
                if (marker == 2) {
                    skip = true;
                    break;
                }
                marker *= 2;
                ++evens;
            }
            x = scalar_step(x);
            if (485 * q <= 306 * (j + 1) || (evens && evens % 2 == 0 && 485 * (q - 1) <= 306 * j) ||
                485 * q - 306 * (j + 1) < scalar_gain(x, q - start.q)) {
                skip = true;
                break;
            }
        }
        if (skip || 485 * q - 306 * P < scalar_gain(x, L) || !scalar_lookahead(x, q))
            continue;
        ++tally.candidates;
        while (x > n) {
            if (x >= (wide(1) << 100)) {
                replay(n);
                ++tally.replays;
                x = n;
                break;
            }
            for (int j = 0; j < J; ++j)
                x = scalar_step(x);
        }
        tally.checksum ^= u32(x);
    }
    return tally;
}
__global__ void audit_high_endpoint(Start base, wide shifted, Result *result) {
    result->hash[0] = jump_walk(base, shifted, result);
}
void audit_wide_handoff() {
    // A known high-excursion start. Derive the endpoint by scalar iteration.
    constexpr Start n = N == 72 ? Start((wide(1) << 71) - 1) : Start(1254251874774375ull);
    wide x = wide(n) + 1;
    do {
        x = scalar_step(x);
    } while (x > n && x < (wide(1) << 100));
    if (x <= n)
        throw std::logic_error("expected high endpoint");
    auto device = allocate<Result>(1);
    check(cudaMemset(device, 0, sizeof(Result)));
    audit_high_endpoint<<<1, 1>>>(n, x, device);
    check(cudaGetLastError());
    Result result;
    check(cudaMemcpy(&result, device, sizeof(result), cudaMemcpyDeviceToHost));
    check(cudaFree(device));
    if (result.count != 1 || result.high[0] != n || result.hash[0] != u32(n))
        throw std::logic_error("high-endpoint handoff failed");
    replay(result.high[0]);
    if constexpr (N == 72)
        printf("high endpoint for 2^71-1 replayed to strict descent\n");
    else
        printf("high endpoint for %llu replayed to strict descent\n", (unsigned long long)n);
}
void audit_preimage_mask(const u32 *device) {
    std::vector<u32> bits(size_t(early_rows) * pre_words);
    check(cudaMemcpy(bits.data(), device, bits.size() * sizeof(u32), cudaMemcpyDeviceToHost));
    u64 removed = 0;
    constexpr u64 binary_period = 1u << early_bits;
    for (u32 row = 0; row < early_rows; ++row) {
        const u32 *words = bits.data() + size_t(row) * pre_words;
        for (u64 n = 4 * row + 3; n < binary_period * modulus; n += binary_period) {
            const u32 pos = (n % modulus) * u64(inv2p()) % modulus;
            const bool stored = (words[pos / 32] >> (pos % 32)) & 1;
            const bool initial = !scalar_gain(n + 1, L);
            bool expected = initial;
            wide x = n + 1;
            int odds = 0;
            for (int k = 1; k <= early_bits; ++k) {
                odds += !(x & 1);
                x = scalar_step(x);
                if (485 * odds - 306 * k < scalar_gain(x, L))
                    expected = false;
            }
            if (expected != stored)
                throw std::logic_error("early mask disagrees with scalar replay");
            if (initial && !expected) {
                // Independently check descent for a representative above the
                // small-start cutoff, using no sieve or jump table.
                replay(Start(n + binary_period * modulus));
                ++removed;
            }
        }
        for (u32 i = modulus; i < 32 * pre_words; ++i) {
            u32 j = i % modulus;
            if (((words[i / 32] >> (i % 32)) & 1) != ((words[j / 32] >> (j % 32)) & 1))
                throw std::logic_error("early mask padding disagrees");
        }
    }
    printf("early mask classes %llu agree; %llu additional representatives descended\n",
           (unsigned long long)early_rows * modulus, (unsigned long long)removed);
}
void audit_computation(const u32 *table) {
    audit_inverse();
    audit_wide_handoff();
    Groups groups;
    // Bound the scalar replay at the two experimental widths. The second
    // 72-bit sample row supplies a live prefix with a known endpoint.
    if constexpr (N == 72)
        prefixes(36, {52957622975ull, 217650040734ull}, {24, 0, 0}, groups);
    else if constexpr (N == 60)
        prefixes(24, {(u64(1) << 24) - 1, u64(pow3(24))}, {24, 1, 0}, groups);
    else
        prefixes(2, {3, 9}, {2, 1, 0}, groups);
    if (groups.size() < 4)
        throw std::logic_error("insufficient live prefix groups for replay");
    const size_t picks[] = {0, groups.size() / 3, 2 * groups.size() / 3, groups.size() - 1};
    for (size_t pick : picks) {
        auto it = groups.begin();
        std::advance(it, pick);
        auto [q, marker, evens] = it->first;
        State state{q, marker, evens};
        Seed seed = it->second[it->second.size() / 2];
        auto cpu = scalar_slice(seed, state), gpu = run(table, D, seed, state);
        if (cpu.candidates != gpu.candidates || cpu.checksum != gpu.checksum ||
            cpu.replays != gpu.replays)
            throw std::logic_error("scalar/GPU disagreement for residue " +
                                   std::to_string(seed.base));
        printf("residue %llu modulo 2^%d lifts %llu candidates %llu checksum %08X agree\n",
               (unsigned long long)seed.base, D, 1ull << (N - D),
               (unsigned long long)gpu.candidates, gpu.checksum);
    }
}
