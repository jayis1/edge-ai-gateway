/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>
/* Independent transitive-closure oracle; no production flood routine. */
static void oracle(unsigned h, unsigned reach[16])
{
    for (unsigned a=0;a<16;++a) {
        reach[a]=0;
        if (!(h&(1u<<a))) continue;
        for (unsigned b=0;b<16;++b) {
            unsigned d=a^b;
            if ((h&(1u<<b)) && (!d || !(d&(d-1)))) reach[a]|=1u<<b;
        }
    }
    for (unsigned k=0;k<16;++k)
        for (unsigned a=0;a<16;++a)
            if (reach[a]&(1u<<k)) reach[a]|=reach[k];
}
int main(void)
{
    for (unsigned h=0;h<65536;++h) {
        unsigned before[16]; oracle(h,before);
        Analysis r=engine_analyze((uint16_t)h);
        unsigned cuts=0,worst=16,loss=0,components=0;
        for (unsigned a=0;a<16;++a)
            if (before[a] && !(before[a]&((1u<<a)-1))) ++components;
        for (unsigned cut=0;cut<16;++cut) {
            unsigned after[16]; oracle(h&~(1u<<cut),after);
            unsigned expected=0;
            for (unsigned a=0;a<16;++a) for (unsigned b=a+1;b<16;++b)
                if (a!=cut && b!=cut && (before[a]&(1u<<b)) && !(after[a]&(1u<<b))) ++expected;
            assert(engine_loss((uint16_t)h,cut)==expected);
            if (expected) cuts|=1u<<cut;
            if (expected>loss) { loss=expected; worst=cut; }
        }
        assert(r.cuts==cuts && r.components==components && r.worst==worst && r.loss==loss);
    }
    uint8_t route[16];
    assert(engine_path(0x000b,0,3,1,route)==0); /* 0-1-3 loses its middle. */
    assert(engine_path(0x000f,0,3,1,route)==3); /* 0-2-3 survives. */
    assert(route[0]==0 && route[1]==2 && route[2]==3);
    assert(engine_path(1,0,0,16,route)==1);
    assert(engine_path(1,0,0,0,route)==0);
    assert(engine_path(1,16,0,16,route)==0);
    assert(engine_path(1,0,0,17,route)==0);
    assert(engine_path(1,0,0,16,0)==0);
    assert(engine_loss(0xffff,16)==0);
    puts("PASS all 65536 retained graphs, every vertex deletion, independent reachability oracle and bypass routes");
}
