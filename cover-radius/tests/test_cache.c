/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include <assert.h>
#include <stdio.h>
static unsigned calls;
static Analysis counted(uint16_t settings)
{
    ++calls;
    return engine_analyze(settings);
}
#define engine_analyze counted
#include "../firmware/wire.c"
#undef engine_analyze
int main(void)
{
    Engine e; engine_init(&e);
    char line[1024];
    assert(wire_encode(&e,line,sizeof line) && calls==1);
    assert(wire_encode(&e,line,sizeof line) && calls==1);
    for (unsigned i=0;i<101;++i) engine_sample(&e,i,1);
    assert(wire_encode(&e,line,sizeof line) && calls==2);
    engine_sample(&e,101,1);
    assert(wire_encode(&e,line,sizeof line) && calls==2);
    engine_init(&e);
    assert(wire_encode(&e,line,sizeof line) && calls==3);
    puts("PASS analysis cache skips unchanged history and invalidates on new evidence and reset");
}
