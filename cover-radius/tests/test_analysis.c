/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>

/* Independent oracle: propagate graph wavefronts from every retained vertex.
 * No population-count distance calculation is used in this oracle. */
static Analysis oracle(unsigned history)
{
    Analysis a={5,0,0,0};
    if (!history) return a;
    unsigned reached=history, frontier=history, distance=0;
    a.radius=0;
    a.near=(uint16_t)history;
    while (frontier) {
        a.radius=(uint16_t)distance;
        a.farthest=(uint16_t)frontier;
        unsigned next=0;
        for (unsigned w=0;w<16;++w) {
            if (!(frontier&(1u<<w))) continue;
            a.distance_sum+=(uint16_t)distance;
            for (unsigned bit=0;bit<4;++bit) next|=1u<<(w^(1u<<bit));
        }
        next&=~reached;
        reached|=next;
        ++distance;
        if (distance==1) a.near|=(uint16_t)next;
        frontier=next;
    }
    return a;
}
int main(void)
{
    for (unsigned h=0;h<65536;++h) {
        Analysis a=engine_analyze((uint16_t)h), b=oracle(h);
        assert(a.radius==b.radius && a.farthest==b.farthest);
        assert(a.distance_sum==b.distance_sum && a.near==b.near);
        if (!h) continue;
        for (unsigned w=0;w<16;++w) {
            Analysis added=engine_analyze((uint16_t)(h|(1u<<w)));
            assert(added.radius<=a.radius);
            assert(added.distance_sum<=a.distance_sum);
            assert((added.near|a.near)==added.near);
        }
    }
    assert(engine_analyze(1).radius==4);
    assert(engine_analyze(1).farthest==(1u<<15));
    assert(engine_analyze(0x8001).radius==2);
    assert(engine_analyze(65535).farthest==65535);
    puts("PASS all 65536 histories against graph wavefronts; every single-word extension");
}
