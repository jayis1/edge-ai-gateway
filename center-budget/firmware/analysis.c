/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"

/* Minimize the maximum distance TO retained observations. This is not
 * covering radius (maximum of minimum distances FROM ambient words).
 * All sixteen candidates are considered, whether observed or not. */
Analysis engine_analyze(uint16_t settings)
{
    Analysis result={5,0,0,0};
    if (!settings) return result;
    for (unsigned candidate=0;candidate<16;++candidate) {
        unsigned worst=0;
        for (unsigned observed=0;observed<16;++observed) {
            if (!(settings&(1u<<observed))) continue;
            unsigned distance=engine_popcount(candidate^observed);
            if (distance>worst) worst=distance;
        }
        if ((settings&(1u<<candidate)) && worst>result.diameter)
            result.diameter=(uint16_t)worst;
        if (worst<result.budget) {
            result.budget=(uint16_t)worst;
            result.centers=0;
        }
        if (worst==result.budget)
            result.centers|=(uint16_t)(1u<<candidate);
    }
    result.observed_centers=(uint16_t)(result.centers&settings);
    return result;
}
