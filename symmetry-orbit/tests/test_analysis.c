/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>

int main(void)
{
    /* Independent lexicographic enumeration. Oracle uses destination-to-source
     * lookup, unlike the production source-to-destination bit scatter. */
    unsigned mapping[24][16], count=0;
    for (unsigned a=0;a<4;++a)
        for (unsigned b=0;b<4;++b)
            for (unsigned c=0;c<4;++c)
                for (unsigned d=0;d<4;++d) {
                    if (a==b || a==c || a==d || b==c || b==d || c==d)
                        continue;
                    unsigned perm[4]={a,b,c,d};
                    for (unsigned source=0;source<4;++source)
                        assert(engine_destination(count,source)==perm[source]);
                    for (unsigned w=0;w<16;++w) {
                        unsigned image=0;
                        for (unsigned dst=0;dst<4;++dst)
                            for (unsigned src=0;src<4;++src)
                                if (perm[src]==dst && ((w>>src)&1))
                                    image |= 1u<<dst;
                        mapping[count][w]=image;
                        assert(engine_permute(w,count)==image);
                    }
                    ++count;
                }
    assert(count==24);
    assert(engine_destination(24,0)==4);
    assert(engine_destination(0,4)==4);
    assert(engine_permute(16,0)==16);
    assert(engine_permute(0,24)==16);
    assert(engine_image(1,24)==0);
    for (unsigned h=0;h<65536;++h) {
        unsigned mask=0,holes=0,best=24,cost=17;
        for (unsigned p=0;p<24;++p) {
            unsigned image=0;
            for (unsigned w=0;w<16;++w)
                if (h&(1u<<w)) image |= 1u<<mapping[p][w];
            assert(engine_image((uint16_t)h,p)==image);
            unsigned missing=image & ~h;
            if (h && image==h) mask |= 1u<<p;
            holes |= missing;
            unsigned n=0;
            for (unsigned w=0;w<16;++w) n += (missing>>w)&1u;
            if (h && p && n<cost) { best=p; cost=n; }
        }
        Analysis actual=engine_analyze((uint16_t)h);
        assert(actual.symmetries==mask);
        assert(actual.holes==holes);
        assert(actual.best==best);
        assert(actual.count==engine_popcount(mask));
        if (h) assert(mask&1u); /* Identity must preserve every nonempty set. */
    }
    assert(engine_analyze(0).count==0);
    assert(engine_analyze(0xffff).count==24);
    assert(engine_analyze(0x8001).count==24);
    assert(engine_analyze(1u<<1).count==6); /* A is fixed; B,C,D may exchange. */
    puts("PASS: all 65536 histories x 24 label permutations; witnesses and empty sentinel");
}
