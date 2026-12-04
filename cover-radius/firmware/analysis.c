/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* The ambient space is every four-bit word, not only reachable settings.
 * Evaluate all nearest distances; never insert mathematical candidates into
 * the acquired history. Runtime is bounded by 256 four-bit comparisons. */
Analysis engine_analyze(uint16_t settings)
{
    Analysis result={5,0,0,0};
    if (!settings) return result;
    result.radius=0;
    for (unsigned target=0;target<16;++target) {
        unsigned nearest=5;
        for (unsigned observed=0;observed<16;++observed) {
            if (!(settings&(1u<<observed))) continue;
            unsigned distance=engine_popcount(target^observed);
            if (distance<nearest) nearest=distance;
        }
        result.distance_sum+=(uint16_t)nearest;
        if (nearest<=1) result.near|=(uint16_t)(1u<<target);
        if (nearest>result.radius) {
            result.radius=(uint16_t)nearest;
            result.farthest=0;
        }
        if (nearest==result.radius)
            result.farthest|=(uint16_t)(1u<<target);
    }
    return result;
}
