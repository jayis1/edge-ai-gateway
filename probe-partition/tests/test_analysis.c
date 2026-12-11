/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>

/* Independent feasibility oracle: a table of sets resolvable within d
 * questions, built layer by layer. No production recursion or popcount. */
static unsigned char feasible[5][65536];
static unsigned ones[4];
static unsigned count(unsigned n)
{
    unsigned result=0;
    for (;n;n/=2) result+=n%2;
    return result;
}
static Analysis oracle(unsigned h)
{
    Analysis a={5,0,0,0};
    if (!h) return a;
    for (unsigned d=0;d<=4;++d) {
        if (feasible[d][h]) { a.depth=(uint16_t)d; break; }
    }
    if (a.depth) {
        for (unsigned b=0;b<4;++b) {
            unsigned hi=h&ones[b],lo=h&(~ones[b]&65535);
            if (hi && lo && feasible[a.depth-1][hi] && feasible[a.depth-1][lo])
                a.probes|=(uint16_t)(1u<<b);
        }
    }
    a.fixed_width=5;
    for (unsigned mask=0;mask<16;++mask) {
        bool distinct=true;
        for (unsigned x=0;x<16;++x) {
            for (unsigned y=x+1;y<16;++y) {
                if ((h&(1u<<x)) && (h&(1u<<y)) && !((x^y)&mask))
                    distinct=false;
            }
        }
        if (!distinct) continue;
        unsigned width=count(mask);
        if (width<a.fixed_width) { a.fixed_width=(uint16_t)width; a.fixed_masks=0; }
        if (width==a.fixed_width) a.fixed_masks|=(uint16_t)(1u<<mask);
    }
    return a;
}
int main(void)
{
    for (unsigned b=0;b<4;++b)
        for (unsigned w=0;w<16;++w)
            if ((w/(1u<<b))%2) ones[b]|=1u<<w;
    for (unsigned h=0;h<65536;++h) feasible[0][h]=(count(h)<=1);
    for (unsigned d=1;d<=4;++d) {
        for (unsigned h=0;h<65536;++h) {
            feasible[d][h]=feasible[d-1][h];
            for (unsigned b=0;b<4;++b) {
                unsigned hi=h&ones[b],lo=h&(~ones[b]&65535);
                if (hi && lo && feasible[d-1][hi] && feasible[d-1][lo])
                    feasible[d][h]=1;
            }
        }
    }
    unsigned adaptive_advantages=0;
    for (unsigned h=0;h<65536;++h) {
        Analysis a=engine_analyze((uint16_t)h),b=oracle(h);
        assert(a.depth==b.depth && a.probes==b.probes);
        assert(a.fixed_width==b.fixed_width && a.fixed_masks==b.fixed_masks);
        if (h) {
            assert(a.depth<=a.fixed_width && a.fixed_width<=4);
            if (a.depth<a.fixed_width) ++adaptive_advantages;
        }
    }
    assert(adaptive_advantages>0);
    Analysis a=engine_analyze(1);
    assert(a.depth==0 && a.probes==0 && a.fixed_width==0 && a.fixed_masks==1);
    a=engine_analyze(65535);
    assert(a.depth==4 && a.probes==15 && a.fixed_width==4 && a.fixed_masks==32768);
    a=engine_analyze(0x8001);
    assert(a.depth==1 && a.probes==15 && a.fixed_width==1 && a.fixed_masks==278);
    printf("PASS all 65536 histories against depth-feasibility and pair-separation oracles; %u adaptive advantages\n",adaptive_advantages);
}
