/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>
/* Independent oracle: span the translated observed words by XOR expansion,
 * rather than enumerating parity constraints as the embedded implementation. */
static unsigned count(unsigned x)
{
    unsigned n=0;
    for (unsigned i=0;i<16;++i) n+=(x>>i)&1u;
    return n;
}
int main(void)
{
    for (unsigned h=0;h<65536;++h) {
        Analysis a=engine_analyze((uint16_t)h);
        if (!h) {
            assert(a.envelope==0 && a.rank==5 && a.checks==0 && a.holes==0);
            continue;
        }
        unsigned anchor=0;
        while (!(h&(1u<<anchor))) ++anchor;
        unsigned span=1;
        for (unsigned w=0;w<16;++w) {
            if (!(h&(1u<<w))) continue;
            unsigned before=span;
            for (unsigned v=0;v<16;++v)
                if (before&(1u<<v)) span|=1u<<(v^w^anchor);
        }
        unsigned envelope=0;
        for (unsigned v=0;v<16;++v)
            if (span&(1u<<v)) envelope|=1u<<(v^anchor);
        assert(a.envelope==envelope);
        assert(a.holes==(envelope&~h));
        assert((a.envelope&h)==h);
        assert(count(envelope)==(1u<<(4-a.rank)));
        unsigned checks=0;
        for (unsigned mask=1;mask<16;++mask) {
            unsigned values=0;
            for (unsigned w=0;w<16;++w)
                if (envelope&(1u<<w)) values|=1u<<(count(w&mask)&1u);
            if (values==1 || values==2) checks|=1u<<mask;
        }
        assert(a.checks==checks);
        assert(count(checks)==(1u<<a.rank)-1u);
        for (unsigned w=0;w<16;++w) {
            Analysis next=engine_analyze((uint16_t)(h|(1u<<w)));
            assert((next.envelope|a.envelope)==next.envelope);
            assert((next.checks&a.checks)==next.checks);
            assert(next.rank<=a.rank);
        }
    }
    Analysis example=engine_analyze((1u<<1)|(1u<<2)|(1u<<4));
    assert(example.envelope==((1u<<1)|(1u<<2)|(1u<<4)|(1u<<7)));
    assert(example.holes==(1u<<7) && example.rank==2);
    assert(engine_analyze(65535).checks==0);
    puts("PASS all 65536 histories: independent affine-span oracle, parity checks, rank, holes and every one-word extension");
}
