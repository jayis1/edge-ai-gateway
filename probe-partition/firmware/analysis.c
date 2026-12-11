/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* Words with A, B, C or D closed, respectively. Filtering by a question
 * strictly reduces both nonempty branches, bounding recursion to four. */
static const uint16_t high[4]={0xaaaa,0xcccc,0xf0f0,0xff00};
static unsigned depth(uint16_t settings)
{
    if (!(settings&(settings-1u))) return 0;
    unsigned best=4;
    for (unsigned bit=0;bit<4;++bit) {
        uint16_t yes=(uint16_t)(settings&high[bit]);
        uint16_t no=(uint16_t)(settings&~high[bit]);
        if (!yes || !no) continue;
        unsigned a=depth(yes),b=depth(no);
        unsigned cost=1+(a>b?a:b);
        if (cost<best) best=cost;
    }
    return best;
}

Analysis engine_analyze(uint16_t settings)
{
    Analysis result={5,0,0,0};
    if (!settings) return result;
    result.depth=(uint16_t)depth(settings);
    if (result.depth) {
        for (unsigned bit=0;bit<4;++bit) {
            uint16_t yes=(uint16_t)(settings&high[bit]);
            uint16_t no=(uint16_t)(settings&~high[bit]);
            if (!yes || !no) continue;
            unsigned a=depth(yes),b=depth(no);
            if (1+(a>b?a:b)==result.depth)
                result.probes|=(uint16_t)(1u<<bit);
        }
    }
    /* Fixed checklists are injective coordinate projections of the retained
     * words. A 16-bit bucket occupancy detects collisions without pairs. */
    result.fixed_width=5;
    for (unsigned mask=0;mask<16;++mask) {
        unsigned buckets=0;
        bool injective=true;
        for (unsigned w=0;w<16;++w) {
            if (!(settings&(1u<<w))) continue;
            unsigned bucket=1u<<(w&mask);
            if (buckets&bucket) { injective=false; break; }
            buckets|=bucket;
        }
        if (!injective) continue;
        unsigned width=engine_popcount(mask);
        if (width<result.fixed_width) {
            result.fixed_width=(uint16_t)width;
            result.fixed_masks=0;
        }
        if (width==result.fixed_width)
            result.fixed_masks|=(uint16_t)(1u<<mask);
    }
    return result;
}
