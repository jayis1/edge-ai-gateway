/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>

/* Independent oracle: expand a ball around EACH observed vertex, then
 * intersect those balls. The first nonempty intersection gives all centers.
 * This intentionally uses graph adjacency, not XOR population counts. */
static Analysis oracle(unsigned history)
{
    Analysis a={5,0,0,0};
    if (!history) return a;
    unsigned balls[16];
    for (unsigned w=0;w<16;++w) balls[w]=1u<<w;
    for (unsigned r=0;r<=4;++r) {
        unsigned intersection=65535;
        bool covers=true;
        for (unsigned w=0;w<16;++w) {
            if (!(history&(1u<<w))) continue;
            intersection&=balls[w];
            if ((balls[w]&history)!=history) covers=false;
        }
        if (intersection && a.budget==5) {
            a.budget=(uint16_t)r;
            a.centers=(uint16_t)intersection;
            a.observed_centers=(uint16_t)(intersection&history);
        }
        if (covers) { a.diameter=(uint16_t)r; break; }
        for (unsigned w=0;w<16;++w) {
            unsigned expanded=balls[w];
            for (unsigned v=0;v<16;++v) {
                if (!(balls[w]&(1u<<v))) continue;
                for (unsigned b=0;b<4;++b) expanded|=1u<<(v^(1u<<b));
            }
            balls[w]=expanded;
        }
    }
    return a;
}
int main(void)
{
    for (unsigned h=0;h<65536;++h) {
        Analysis a=engine_analyze((uint16_t)h),b=oracle(h);
        assert(a.budget==b.budget && a.centers==b.centers);
        assert(a.diameter==b.diameter && a.observed_centers==b.observed_centers);
        if (!h) continue;
        assert(a.budget<=a.diameter && 2*a.budget>=a.diameter);
        for (unsigned w=0;w<16;++w) {
            Analysis added=engine_analyze((uint16_t)(h|(1u<<w)));
            assert(added.budget>=a.budget && added.diameter>=a.diameter);
            if (added.budget==a.budget) assert((added.centers|a.centers)==a.centers);
        }
    }
    assert(engine_analyze(1).budget==0 && engine_analyze(1).centers==1);
    assert(engine_analyze(0x8001).budget==2);
    assert(engine_analyze(0x8001).observed_centers==0);
    assert(engine_analyze(65535).budget==4);
    assert(engine_analyze(65535).centers==65535);
    puts("PASS all 65536 histories against ball-intersection oracle and every nonempty extension");
}
