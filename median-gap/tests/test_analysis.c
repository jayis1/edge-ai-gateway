/* Author: jayis1. SPDX-License-Identifier: MIT */
/* Independent oracle: each coordinate of the median minimizes the sum of
 * Hamming distances to the three inputs. This does not use bitwise majority. */
#include "engine.h"
#include <assert.h>
#include <stdio.h>
static unsigned distance(unsigned a, unsigned b)
{
    unsigned n=0;
    for (unsigned i=0;i<4;++i) n+=((a>>i)&1)!=((b>>i)&1);
    return n;
}
static unsigned oracle(unsigned a, unsigned b, unsigned c)
{
    unsigned best=0, score=100;
    for (unsigned w=0;w<16;++w) {
        unsigned cost=distance(a,w)+distance(b,w)+distance(c,w);
        if (cost<score) { score=cost; best=w; }
    }
    return best;
}
int main(void)
{
    unsigned med[16][16][16];
    for (unsigned a=0;a<16;++a)
        for (unsigned b=0;b<16;++b)
            for (unsigned c=0;c<16;++c) med[a][b][c]=oracle(a,b,c);
    for (unsigned h=0;h<65536;++h) {
        unsigned counts[16]={0}, triples=0, largest=0, first=16, holes=0;
        for (unsigned a=0;a<16;++a) if (h&(1u<<a))
            for (unsigned b=a+1;b<16;++b) if (h&(1u<<b))
                for (unsigned c=b+1;c<16;++c) if (h&(1u<<c))
                    ++counts[med[a][b][c]];
        for (unsigned w=0;w<16;++w) {
            assert(engine_support((uint16_t)h,w)==counts[w]);
            if (!(h&(1u<<w)) && counts[w]) {
                holes|=1u<<w;
                triples+=counts[w];
                if (counts[w]>largest) largest=counts[w];
                if (first==16) first=w;
            }
        }
        Analysis r=engine_analyze((uint16_t)h);
        assert(r.holes==holes && r.triples==triples);
        assert(r.max_support==largest && r.first==first);
        uint8_t witness[3];
        for (unsigned w=0;w<16;++w) {
            bool found=engine_witness((uint16_t)h,w,witness);
            assert(found==(counts[w]>0));
            if (found) {
                assert(witness[0]<witness[1] && witness[1]<witness[2]);
                assert((h&(1u<<witness[0])) && (h&(1u<<witness[1])) && (h&(1u<<witness[2])));
                assert(med[witness[0]][witness[1]][witness[2]]==w);
            }
        }
    }
    assert(!engine_witness(65535,16,(uint8_t[3]){0}));
    assert(!engine_witness(65535,0,NULL));
    assert(engine_support(65535,16)==0);
    assert(engine_analyze((1u<<3)|(1u<<5)|(1u<<6)).holes==128);
    assert(engine_analyze(0).first==16);
    puts("PASS all 65536 retained sets: independent Hamming-minimizer oracle, support and witnesses");
}
