#include "shortcut.hpp"

#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {

struct Group {
    unsigned leader, weight, odds;
    mpz_class low;
};

struct Edge {
    unsigned parent, stage;
};

unsigned root(const std::vector<Edge>& forest, unsigned id) {
    while (forest[id].parent != id) {
        id = forest[id].parent;
    }
    return id;
}

void collect(std::vector<Group>& groups, std::vector<Edge>& forest, unsigned stage) {
    std::sort(groups.begin(), groups.end(), [](const Group& a, const Group& b) {
        if (a.odds != b.odds) {
            return a.odds < b.odds;
        }
        const int comparison = mpz_cmp(a.low.get_mpz_t(), b.low.get_mpz_t());
        return comparison ? comparison < 0 : a.leader < b.leader;
    });
    unsigned count = 0;
    for (auto& group : groups) {
        if (count && groups[count - 1].odds == group.odds && groups[count - 1].low == group.low) {
            auto& leader = groups[count - 1];
            leader.weight += group.weight;
            forest[group.leader] = {leader.leader, stage};
            continue;
        }
        if (&group != &groups[count]) {
            groups[count] = std::move(group);
        }
        ++count;
    }
    groups.resize(count);
}

} // namespace

int main(int argc, char** argv) {
    if (argc < 6) {
        throw std::runtime_error("usage: group COUNT ANCHOR_OFFSET LEADERS FOREST STAGE [STAGE ...]");
    }
    const unsigned count = std::stoul(argv[1]), anchor = std::stoul(argv[2]);
    if (!count || count > (1U << 20) || anchor >= count) {
        throw std::runtime_error("invalid interval length or anchor offset");
    }
    std::vector<unsigned> stages;
    for (int a = 5; a < argc; ++a) {
        stages.push_back(std::stoul(argv[a]));
        if ((!stages.empty() && !stages.back()) ||
            (a > 5 && stages[stages.size() - 2] >= stages.back())) {
            throw std::runtime_error("stages must be positive and strictly increasing");
        }
    }

    std::string input;
    std::cin >> input;
    const mpz_class residue(input, 16);
    if (residue < 0 || mpz_sizeinbase(residue.get_mpz_t(), 2) > stages.back()) {
        throw std::runtime_error("input must be B modulo 2^last_stage in hexadecimal");
    }
    std::vector<Edge> forest(count);
    std::vector<Group> groups;
    groups.reserve(count);
    for (unsigned i = 0; i < count; ++i) {
        groups.push_back({i, 1, 0, i});
        forest[i] = {i, 0};
    }

    unsigned previous = 0;
    std::cout << "stage\tleaders\tmerged_offsets\tanchor_leader\tanchor_weight\tmax_weight\tseconds\n";
    for (unsigned stage : stages) {
        const auto started = std::chrono::steady_clock::now();
        mpz_class digit;
        mpz_fdiv_r_2exp(digit.get_mpz_t(), residue.get_mpz_t(), stage);
        digit >>= previous;
        for (auto& group : groups) {
            if (digit != 0) {
                group.low += digit * collatz::power3(group.odds);
            }
            for (unsigned i = previous; i < stage;) {
                const auto width = std::min(collatz::width, stage - i);
                group.odds += collatz::advance(group.low, width);
                i += width;
            }
        }
        collect(groups, forest, stage);
        previous = stage;

        const auto anchor_leader = root(forest, anchor);
        unsigned anchor_weight = 0, max_weight = 0;
        for (const auto& group : groups) {
            if (group.leader == anchor_leader) {
                anchor_weight = group.weight;
            }
            max_weight = std::max(max_weight, group.weight);
        }
        const std::chrono::duration<double> duration = std::chrono::steady_clock::now() - started;
        std::cout << stage << '\t' << groups.size() << '\t' << count - groups.size() << '\t'
                  << anchor_leader << '\t' << anchor_weight << '\t' << max_weight << '\t'
                  << duration.count() << std::endl;
    }

    std::sort(groups.begin(), groups.end(), [](const Group& a, const Group& b) {
        return a.leader < b.leader;
    });
    std::ofstream leaders(argv[3]), mapping(argv[4]);
    if (!leaders || !mapping) {
        throw std::runtime_error("could not open outputs");
    }
    leaders << "offset\tmultiplicity\tstage\todd_count\tlow_hex\n";
    for (const auto& group : groups) {
        leaders << group.leader << '\t' << group.weight << '\t' << previous << '\t'
                << group.odds << '\t' << group.low.get_str(16) << '\n';
    }
    mapping << "offset\tparent\tmerge_stage\tleader\n";
    for (unsigned i = 0; i < count; ++i) {
        mapping << i << '\t' << forest[i].parent << '\t' << forest[i].stage << '\t'
                << root(forest, i) << '\n';
    }
    leaders.flush();
    mapping.flush();
    if (!leaders || !mapping) {
        throw std::runtime_error("could not write outputs");
    }
}
