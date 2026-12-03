/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* Four-dimensional cube adjacency, restricted to retained words. A frontier
 * expansion visits each surviving vertex once and allocates no heap storage. */
static uint16_t flood(uint16_t settings, unsigned seed)
{
    uint16_t reached = (uint16_t)(1u << seed);
    uint16_t pending = reached;
    while (pending) {
        unsigned word = 0;
        while (!(pending & (1u << word))) ++word;
        pending &= (uint16_t)~(1u << word);
        for (unsigned bit = 0; bit < 4; ++bit) {
            uint16_t next = (uint16_t)(1u << (word ^ (1u << bit)));
            if ((settings & next) && !(reached & next)) {
                reached |= next;
                pending |= next;
            }
        }
    }
    return reached;
}

/* Count connected unordered pairs inside each remaining component. */
static unsigned connected_pairs(uint16_t settings, unsigned *components)
{
    unsigned pairs = 0;
    *components = 0;
    while (settings) {
        unsigned seed = 0;
        while (!(settings & (1u << seed))) ++seed;
        uint16_t group = flood(settings, seed);
        unsigned n = engine_popcount(group);
        pairs += n * (n - 1) / 2;
        settings &= (uint16_t)~group;
        ++*components;
    }
    return pairs;
}

unsigned engine_loss(uint16_t settings, unsigned removed)
{
    if (removed >= 16 || !(settings & (1u << removed))) return 0;
    /* Only the removed vertex's original component can split. Endpoints
     * involving that vertex are EXCLUDED: lost endpoints aren't bypasses. */
    uint16_t group = flood(settings, removed);
    unsigned survivors = engine_popcount(group) - 1;
    if (survivors < 2) return 0;
    unsigned components;
    unsigned remaining = connected_pairs(group & (uint16_t)~(1u << removed), &components);
    return survivors * (survivors - 1) / 2 - remaining;
}

Analysis engine_analyze(uint16_t settings)
{
    Analysis result = {0, 0, 0, 16};
    unsigned components;
    (void)connected_pairs(settings, &components);
    result.components = (uint8_t)components;
    for (unsigned removed = 0; removed < 16; ++removed) {
        unsigned loss = engine_loss(settings, removed);
        if (loss) result.cuts |= (uint16_t)(1u << removed);
        if (loss > result.loss) {
            result.loss = (uint8_t)loss;
            result.worst = (uint8_t)removed;
        }
    }
    return result;
}

unsigned engine_path(uint16_t settings, unsigned start, unsigned end,
                     unsigned removed, uint8_t output[16])
{
    if (!output || start >= 16 || end >= 16 || removed > 16) return 0;
    if (removed < 16) settings &= (uint16_t)~(1u << removed);
    if (!(settings & (1u << start)) || !(settings & (1u << end))) return 0;
    uint8_t queue[16], parent[16];
    unsigned head = 0, tail = 1;
    queue[0] = (uint8_t)start;
    for (unsigned i = 0; i < 16; ++i) parent[i] = 16;
    parent[start] = (uint8_t)start;
    while (head < tail && parent[end] == 16) {
        unsigned current = queue[head++];
        /* Numeric neighbor order gives a reproducible shortest witness. */
        for (unsigned next = 0; next < 16; ++next) {
            unsigned difference = current ^ next;
            if (!difference || (difference & (difference - 1))) continue;
            if (!(settings & (1u << next)) || parent[next] != 16) continue;
            parent[next] = (uint8_t)current;
            queue[tail++] = (uint8_t)next;
        }
    }
    if (parent[end] == 16) return 0;
    unsigned length = 0, current = end;
    for (;;) {
        output[length++] = (uint8_t)current;
        if (current == start) break;
        current = parent[current];
    }
    for (unsigned i = 0; i < length / 2; ++i) {
        uint8_t swap = output[i];
        output[i] = output[length - i - 1];
        output[length - i - 1] = swap;
    }
    return length;
}
