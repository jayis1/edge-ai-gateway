/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* The median minimizes total Hamming distance to three words. Its bits are
 * coordinate-wise majorities, NOT a vote among simultaneous input channels.
 * Distinct unordered triples avoid weighting repeated visits or permutations.
 * Triples with repeated words cannot produce a missing median. */
static unsigned median(unsigned a, unsigned b, unsigned c)
{
    return (a & b) | (a & c) | (b & c);
}

static void census(uint16_t settings, uint16_t counts[16])
{
    for (unsigned w=0;w<16;++w)
        counts[w]=0;
    for (unsigned a=0;a<16;++a) {
        if (!(settings & (1u<<a)))
            continue;
        for (unsigned b=a+1;b<16;++b) {
            if (!(settings & (1u<<b)))
                continue;
            for (unsigned c=b+1;c<16;++c) {
                if (settings & (1u<<c))
                    ++counts[median(a,b,c)];
            }
        }
    }
}

Analysis engine_analyze(uint16_t settings)
{
    Analysis result={0,0,0,16};
    uint16_t counts[16];
    census(settings,counts);
    for (unsigned w=0;w<16;++w) {
        /* Retained medians are supported, but not gaps. We do not add inferred
         * words to the evidence or recursively use them as new parents. */
        if ((settings & (1u<<w)) || !counts[w])
            continue;
        result.holes |= (uint16_t)(1u<<w);
        result.triples += counts[w];
        if (counts[w] > result.max_support)
            result.max_support=counts[w];
        if (result.first==16)
            result.first=(uint8_t)w;
    }
    return result;
}

unsigned engine_support(uint16_t settings, unsigned target)
{
    if (target>=16)
        return 0;
    uint16_t counts[16];
    census(settings,counts);
    return counts[target];
}

bool engine_witness(uint16_t settings, unsigned target, uint8_t output[3])
{
    if (!output || target>=16)
        return false;
    /* Increasing loops provide a stable, inspectable witness, not a physical
     * priority order. Caller storage is unchanged when no witness exists. */
    for (unsigned a=0;a<16;++a) {
        if (!(settings & (1u<<a)))
            continue;
        for (unsigned b=a+1;b<16;++b) {
            if (!(settings & (1u<<b)))
                continue;
            for (unsigned c=b+1;c<16;++c) {
                if (!(settings & (1u<<c)) || median(a,b,c)!=target)
                    continue;
                output[0]=(uint8_t)a;
                output[1]=(uint8_t)b;
                output[2]=(uint8_t)c;
                return true;
            }
        }
    }
    return false;
}
