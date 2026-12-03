/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>
/* Host-only dynamic program: coverage of each subset and its optimal contained
 * representative. Unlike the embedded search, this allocates the whole lattice. */
static uint32_t coverage[65536];
static uint16_t best[65536];
static unsigned count(unsigned x)
{
    unsigned n=0;
    for (unsigned i=0;i<16;++i) n+=(x>>i)&1;
    return n;
}
static uint32_t cell(unsigned word)
{
    uint32_t out=0;
    unsigned pair=0;
    for (unsigned a=0;a<4;++a)
        for (unsigned b=a+1;b<4;++b,++pair)
            out |= 1u << (pair*4+((word>>a)&1)+2*((word>>b)&1));
    return out;
}
int main(void)
{
    for (unsigned h=0;h<65536;++h) {
        best[h]=(uint16_t)h;
        for (unsigned w=0;w<16;++w)
            if (h&(1u<<w)) coverage[h] |= cell(w);
        uint16_t mandatory=0;
        for (unsigned w=0;w<16;++w) {
            if (!(h&(1u<<w))) continue;
            unsigned sub=h^(1u<<w);
            if (coverage[sub]!=coverage[h]) {
                mandatory |= (uint16_t)(1u<<w);
                continue;
            }
            unsigned b=best[sub];
            if (count(b)<count(best[h]) || (count(b)==count(best[h]) && b<best[h]))
                best[h]=(uint16_t)b;
        }
        Analysis a=engine_analyze((uint16_t)h);
        assert(a.basis==best[h]);
        assert(a.size==count(best[h]));
        assert(a.essential==mandatory);
        assert(a.saved==count(h)-count(best[h]));
        assert(engine_project((uint16_t)h)==coverage[h]);
        assert((a.basis & ~h)==0 && coverage[a.basis]==coverage[h]);
        assert((a.essential & ~a.basis)==0);
        for (unsigned w=0;w<16;++w)
            if (a.basis&(1u<<w)) assert(coverage[a.basis^(1u<<w)]!=coverage[h]);
    }
    assert(engine_analyze(65535).size==5);
    assert(engine_analyze(0).basis==0);
    puts("PASS: all 65536 histories, optimal numeric tie break, exact coverage, essentials and removal witnesses");
}
