/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* Fixed-size exact set cover over at most sixteen observed words. No inferred
 * configuration may enter the replay plan. Recursion depth is at most sixteen;
 * all search data live in caller-owned storage, never the interrupt handler. */
typedef struct {
    uint32_t cells[16];
    uint32_t suffix[17];
    uint32_t goal;
    uint16_t bits[16];
    uint16_t best;
    unsigned length;
    unsigned size;
} Search;

static void visit(Search *s, unsigned index, uint16_t chosen,
                  unsigned size, uint32_t covered)
{
    if (covered == s->goal) {
        /* Numeric bitset order is the specified deterministic tie breaker.
         * It is NOT the lexicographic order of sorted word lists. */
        if (size < s->size || (size == s->size && chosen < s->best)) {
            s->best = chosen;
            s->size = size;
        }
        return;
    }
    if (index == s->length || size >= s->size)
        return;
    /* Even taking every remaining word cannot fill a lost cell. */
    if ((covered | s->suffix[index]) != s->goal)
        return;
    visit(s, index + 1, chosen, size, covered);
    uint32_t added = covered | s->cells[index];
    if (added != covered)
        visit(s, index + 1, (uint16_t)(chosen | s->bits[index]), size + 1, added);
}

Analysis engine_analyze(uint16_t settings)
{
    Analysis result = {0, 0, 0, 0};
    Search search;
    search.length = 0;
    search.goal = 0;
    search.best = settings;
    for (unsigned w = 0; w < 16; ++w) {
        if (!(settings & (1u << w)))
            continue;
        unsigned i = search.length++;
        search.bits[i] = (uint16_t)(1u << w);
        search.cells[i] = engine_relation_cell((uint8_t)w);
        search.goal |= search.cells[i];
    }
    search.size = search.length;
    search.suffix[search.length] = 0;
    for (unsigned i = search.length; i > 0; --i)
        search.suffix[i-1] = search.suffix[i] | search.cells[i-1];
    /* A unique pair cell forces its sole witnessing word into every cover,
     * regardless of optimality. Being in the selected basis alone does not. */
    for (unsigned i = 0; i < search.length; ++i) {
        uint32_t others = 0;
        for (unsigned j = 0; j < search.length; ++j)
            if (i != j)
                others |= search.cells[j];
        if (others != search.goal)
            result.essential |= search.bits[i];
    }
    visit(&search, 0, 0, 0, 0);
    result.basis = search.best;
    result.size = (uint16_t)search.size;
    result.saved = (uint8_t)(search.length - search.size);
    return result;
}
