/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* A row gives the DESTINATION of each source bit A,B,C,D. Stable protocol
 * indices are lexicographic; identity is zero. No bit inversion is permitted. */
static const uint8_t permutations[24][4] = {
    {0,1,2,3}, {0,1,3,2}, {0,2,1,3}, {0,2,3,1}, {0,3,1,2}, {0,3,2,1},
    {1,0,2,3}, {1,0,3,2}, {1,2,0,3}, {1,2,3,0}, {1,3,0,2}, {1,3,2,0},
    {2,0,1,3}, {2,0,3,1}, {2,1,0,3}, {2,1,3,0}, {2,3,0,1}, {2,3,1,0},
    {3,0,1,2}, {3,0,2,1}, {3,1,0,2}, {3,1,2,0}, {3,2,0,1}, {3,2,1,0}
};

unsigned engine_destination(unsigned permutation, unsigned source)
{
    if (permutation >= 24 || source >= 4)
        return 4; /* Sentinel cannot be a legitimate coordinate. */
    return permutations[permutation][source];
}

unsigned engine_permute(unsigned word, unsigned permutation)
{
    if (word >= 16 || permutation >= 24)
        return 16;
    unsigned result = 0;
    for (unsigned source = 0; source < 4; ++source) {
        if (word & (1u << source))
            result |= 1u << permutations[permutation][source];
    }
    return result;
}

unsigned engine_image(uint16_t settings, unsigned permutation)
{
    if (permutation >= 24)
        return 0;
    unsigned image = 0;
    for (unsigned word = 0; word < 16; ++word) {
        if (settings & (1u << word))
            image |= 1u << engine_permute(word, permutation);
    }
    return image;
}

Analysis engine_analyze(uint16_t settings)
{
    Analysis result = {0, 0, 0, 24};
    /* The empty set is algebraically invariant, but exposes no empirical
     * symmetry evidence. Keep it separate from 24 supported permutations. */
    if (!settings)
        return result;
    unsigned best_cost = 17;
    for (unsigned p = 0; p < 24; ++p) {
        unsigned image = engine_image(settings, p);
        unsigned missing = image & ~(unsigned)settings;
        if (!missing) {
            /* Permutation is bijective, so containment here implies equality. */
            result.symmetries |= 1u << p;
            ++result.count;
        }
        result.holes |= (uint16_t)missing;
        unsigned cost = engine_popcount(missing);
        if (p && cost < best_cost) {
            result.best = (uint8_t)p;
            best_cost = cost;
        }
    }
    return result;
}
