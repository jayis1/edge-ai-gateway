/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>

/* Independent oracle: each absent local pattern excludes an entire cylinder
 * of full words. Intersecting allowed cylinders is not the firmware's loop
 * over candidate words and search for a matching retained word. */
static unsigned oracle(unsigned history, unsigned order)
{
    unsigned result = 65535;
    for (unsigned scope = 1; scope < 16; ++scope) {
        if (engine_popcount(scope) != order) continue;
        for (unsigned pattern = 0; pattern < 16; ++pattern) {
            if (pattern & ~scope) continue;
            unsigned cylinder = 0;
            for (unsigned word = 0; word < 16; ++word)
                if ((word & scope) == pattern) cylinder |= 1u << word;
            if (!(history & cylinder)) result &= ~cylinder;
        }
    }
    return result;
}
int main(void)
{
    Engine e;
    engine_init(&e);
    assert(engine_depth(&e) == 0);
    assert(engine_closure(&e, 0) == 0);
    assert(engine_closure(&e, 5) == 0);
    for (unsigned history = 0; history < 65536; ++history) {
        e.settings = (uint16_t)history;
        unsigned depth = 0, previous = 65535;
        for (unsigned order = 1; order <= 4; ++order) {
            unsigned want = oracle(history, order);
            unsigned got = engine_closure(&e, order);
            assert(got == want);
            assert((got & history) == history);
            assert((got | previous) == previous);
            previous = got;
            if (history && !depth && got == history) depth = order;
        }
        assert(previous == history);
        assert(engine_depth(&e) == depth);
    }
    e.settings = 0x8001;
    assert(engine_depth(&e) == 2);
    assert(engine_closure(&e, 1) == 65535);
    e.settings = 0x6996; /* Four-bit odd parity: every triple is present. */
    assert(engine_depth(&e) == 4);
    assert(engine_closure(&e, 3) == 65535);
    e.settings = 65535;
    assert(engine_depth(&e) == 1);
    puts("PASS: all 65536 histories, orders 1..4 and nested closure invariants");
}
