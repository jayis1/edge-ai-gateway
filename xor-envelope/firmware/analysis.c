/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* A parity equation uses a nonzero coordinate mask and one right-hand bit.
 * Enumerate all fifteen possibilities; unlike the host span construction this
 * discovers the dual constraints directly. No heap, recursion or unbounded
 * searches are needed. Empty evidence is explicitly not a universal model. */
static unsigned parity(unsigned word)
{
    word ^= word >> 2;
    word ^= word >> 1;
    return word & 1u;
}

Analysis engine_analyze(uint16_t settings)
{
    Analysis result = {0, 5, 0, 0};
    if (!settings)
        return result;
    unsigned anchor = 0;
    while (!(settings & (1u << anchor)))
        ++anchor;
    for (unsigned mask = 1; mask < 16; ++mask) {
        unsigned expected = parity(anchor & mask);
        bool consistent = true;
        for (unsigned word = 0; word < 16; ++word) {
            if (!(settings & (1u << word)))
                continue;
            if (parity(word & mask) != expected) {
                consistent = false;
                break;
            }
        }
        if (consistent)
            result.checks |= (uint16_t)(1u << mask);
    }
    /* Intersect all surviving equations. The affine envelope contains the
     * observations but may contain additional words never physically reached. */
    for (unsigned word = 0; word < 16; ++word) {
        bool admitted = true;
        for (unsigned mask = 1; mask < 16; ++mask) {
            if (!(result.checks & (1u << mask)))
                continue;
            if (parity((word ^ anchor) & mask)) {
                admitted = false;
                break;
            }
        }
        if (admitted)
            result.envelope |= (uint16_t)(1u << word);
    }
    /* A nonempty affine subspace has power-of-two size. Its codimension is
     * the number of independent checks, not the count of all implied checks. */
    unsigned size = engine_popcount(result.envelope);
    result.rank = 4;
    while (size > 1) {
        --result.rank;
        size >>= 1;
    }
    result.holes = (uint16_t)(result.envelope & ~settings);
    return result;
}
