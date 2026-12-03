/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* A shortest hypercube path changes each differing coordinate once. Every
 * subset of those coordinates defines one intermediate word on some shortest
 * path. Enumerating submasks includes both endpoints without inventing motion.
 * Only observed endpoints are parents; inferred words never become parents. */
static uint16_t interval(unsigned a, unsigned b)
{
    const unsigned difference=a^b;
    unsigned subset=difference;
    uint16_t words=0;
    for (;;) {
        words|=(uint16_t)(1u<<(a^subset));
        if (!subset) break;
        subset=(subset-1u)&difference;
    }
    return words;
}

Analysis engine_analyze(uint16_t settings)
{
    Analysis result={settings,0,0,0};
    /* At most 120 pairs and sixteen members per interval. Counters fit uint16.
     * Empty/singleton evidence has no pair comparison, not a passed trial. */
    for (unsigned a=0;a<16;++a) {
        if (!(settings&(1u<<a))) continue;
        for (unsigned b=a+1;b<16;++b) {
            if (!(settings&(1u<<b))) continue;
            uint16_t members=interval(a,b);
            unsigned missing=engine_popcount(members & (uint16_t)~settings);
            result.envelope|=members;
            if (missing) ++result.pair_gaps;
            if (missing>result.max_missing)
                result.max_missing=(uint16_t)missing;
        }
    }
    result.holes=(uint16_t)(result.envelope & (uint16_t)~settings);
    return result;
}
