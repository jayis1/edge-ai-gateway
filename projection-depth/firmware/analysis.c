/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* Construct each local table once. A bit indexed by (word & scope) is an
 * observed local assignment; gaps between those indices are intentional. */
unsigned engine_closure(const Engine *e, unsigned order)
{
    if (!e || order < 1 || order > 4)
        return 0;
    if (order == 4)
        return e->settings;
    uint16_t patterns[16] = {0};
    for (unsigned scope = 1; scope < 16; ++scope) {
        if (engine_popcount(scope) != order)
            continue;
        for (unsigned word = 0; word < 16; ++word) {
            if (e->settings & (1u << word))
                patterns[scope] |= (uint16_t)(1u << (word & scope));
        }
    }
    unsigned result = 0;
    for (unsigned word = 0; word < 16; ++word) {
        bool supported = true;
        for (unsigned scope = 1; scope < 16; ++scope) {
            if (engine_popcount(scope) != order)
                continue;
            if (!(patterns[scope] & (1u << (word & scope)))) {
                supported = false;
                break;
            }
        }
        if (supported)
            result |= 1u << word;
    }
    return result;
}

unsigned engine_depth(const Engine *e)
{
    if (!e || !e->settings)
        return 0; /* Empty evidence is not a discovered order-one mechanism. */
    for (unsigned order = 1; order < 4; ++order) {
        if (engine_closure(e, order) == e->settings)
            return order;
    }
    return 4; /* The full projection always reproduces the observed relation. */
}
