/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>
/* Independent oracle: metric equality, not the production submask expansion. */
static unsigned distance(unsigned a, unsigned b)
{
    unsigned n=0;
    for (unsigned i=0;i<4;++i) n+=((a^b)>>i)&1u;
    return n;
}
int main(void)
{
    for (unsigned h=0;h<65536;++h) {
        unsigned envelope=h, pairs=0, maximum=0;
        for (unsigned a=0;a<16;++a) {
            if (!(h&(1u<<a))) continue;
            for (unsigned b=a+1;b<16;++b) {
                if (!(h&(1u<<b))) continue;
                unsigned missing=0;
                for (unsigned w=0;w<16;++w) {
                    if (distance(a,w)+distance(w,b)!=distance(a,b)) continue;
                    envelope|=1u<<w;
                    if (!(h&(1u<<w))) ++missing;
                }
                pairs+=missing>0;
                if (missing>maximum) maximum=missing;
            }
        }
        Analysis actual=engine_analyze((uint16_t)h);
        assert(actual.envelope==envelope);
        assert(actual.pair_gaps==pairs);
        assert(actual.max_missing==maximum);
        assert(actual.holes==(envelope&~h));
    }
    /* One observed path is not coverage of every shortest path. */
    Analysis a=engine_analyze((1u<<0)|(1u<<1)|(1u<<3));
    assert(a.holes==(1u<<2) && a.pair_gaps==1 && a.max_missing==1);
    a=engine_analyze((1u<<0)|(1u<<15));
    assert(a.envelope==65535 && a.max_missing==14 && a.pair_gaps==1);
    /* A one-step union is not its recursively completed convex hull. */
    a=engine_analyze((1u<<1)|(1u<<2)|(1u<<4));
    assert(a.envelope==127 && !(a.envelope&(1u<<7)));
    puts("PASS all 65536 retained sets: independent Hamming-distance oracle");
}
