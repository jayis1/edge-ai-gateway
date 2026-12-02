/* Author: jayis1. SPDX-License-Identifier: MIT */
#ifndef SYMMETRY_ENGINE_H
#define SYMMETRY_ENGINE_H
#include <stdint.h>
#include <stdbool.h>
#define HOLD_MS 100u

/* Fault values are exclusive terminal causes, not combinable flags. */
enum { F_NONE, F_CONFIG, F_WATCHDOG, F_INPUT, F_EXHAUST };
typedef struct {
    uint32_t now;
    uint32_t samples;
    uint32_t gaps;
    uint32_t missed;
    uint32_t tx_errors;
    uint32_t visits;
    uint32_t coverage;
    uint32_t qualified_ms;
    uint32_t unknown_ms;
    uint16_t settings;
    uint16_t hold;
    uint8_t raw;
    uint8_t credited;
    uint8_t seeded;
    uint8_t fault;
} Engine;
void engine_init(Engine *e);
void engine_sample(Engine *e, uint32_t now, uint8_t raw);
void engine_fault(Engine *e, uint8_t fault);
void engine_tx_error(Engine *e);
bool engine_valid(const Engine *e);
uint32_t engine_project(uint16_t settings);
uint32_t engine_relation_cell(uint8_t mask);
/* Lexicographic source-to-destination permutations of A,B,C,D. */
unsigned engine_destination(unsigned permutation, unsigned source);
unsigned engine_permute(unsigned word, unsigned permutation);
unsigned engine_image(uint16_t settings, unsigned permutation);
typedef struct {
    uint32_t symmetries; /* Bit p: permutation p preserves the retained set. */
    uint16_t holes;     /* Union of missing images across ALL permutations. */
    uint8_t count;
    uint8_t best;       /* Least-defect nonidentity p; 24 means no evidence. */
} Analysis;
Analysis engine_analyze(uint16_t settings);
unsigned engine_popcount(uint32_t value);
unsigned engine_suggest(const Engine *e);
#endif
