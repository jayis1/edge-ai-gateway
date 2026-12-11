/* Author: jayis1. SPDX-License-Identifier: MIT */
#include "engine.h"
#include "wire.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
static void qualify(Engine *e, unsigned word)
{
    engine_sample(e,e->now+1,(uint8_t)word);
    for (unsigned i=0;i<100;++i) engine_sample(e,e->now+1,(uint8_t)word);
    assert(engine_valid(e));
}
int main(void)
{
    for (unsigned a=0;a<16;++a) {
        for (unsigned b=0;b<16;++b) {
            Engine e; engine_init(&e);
            qualify(&e,a); qualify(&e,b);
            assert(e.settings==((1u<<a)|(1u<<b)));
            assert(e.visits==(a==b?1u:2u));
        }
    }
    Engine e; engine_init(&e);
    engine_sample(&e,10,3);
    for (unsigned t=11;t<110;++t) engine_sample(&e,t,3);
    assert(!e.visits);
    engine_sample(&e,110,3); assert(e.visits==1);
    engine_sample(&e,111,1); engine_sample(&e,112,3);
    assert(!e.hold && e.visits==1);
    engine_sample(&e,117,3);
    assert(e.gaps==1 && e.missed==4 && !e.hold);
    qualify(&e,1);
    char frame[1024];
    assert(wire_crc("123456789",9)==0x29b1);
    assert(wire_encode(&e,frame,sizeof frame));
    assert(strncmp(frame,"QP1,",4)==0);
    assert(!wire_encode(&e,frame,4));
    assert(!wire_encode(&e,NULL,sizeof frame));
    engine_init(&e); qualify(&e,0);
    e.samples=UINT32_MAX-1;
    e.qualified_ms=UINT32_MAX-102;
    assert(engine_valid(&e));
    engine_sample(&e,e.now+1,0);
    assert(e.samples==UINT32_MAX && e.fault==F_NONE && engine_valid(&e));
    Engine before=e;
    engine_sample(&e,e.now+1,0);
    assert(e.fault==F_EXHAUST && e.settings==before.settings);
    assert(e.samples==before.samples && e.qualified_ms==before.qualified_ms);
    assert(engine_valid(&e) && wire_encode(&e,frame,sizeof frame));
    engine_init(&e); e.now=UINT32_MAX-50; e.seeded=1; e.samples=1;
    qualify(&e,0); assert(e.visits==1 && engine_valid(&e));
    e.tx_errors=UINT32_MAX; engine_tx_error(&e); assert(e.tx_errors==UINT32_MAX);
    engine_fault(&e,F_CONFIG); engine_fault(&e,F_INPUT); assert(e.fault==F_CONFIG);
    before=e; engine_sample(&e,e.now+1,15);
    assert(e.samples==before.samples && e.settings==before.settings);
    engine_init(&e); engine_sample(&e,1,16); assert(e.fault==F_INPUT);
    /* Configuration and watchdog initialization faults precede acquisition.
     * A CRC-valid snapshot must not re-label a running session as startup. */
    for (unsigned fault=F_CONFIG;fault<=F_WATCHDOG;++fault) {
        engine_init(&e);
        engine_fault(&e,(uint8_t)fault);
        assert(engine_valid(&e) && wire_encode(&e,frame,sizeof frame));
        engine_init(&e); qualify(&e,0);
        engine_fault(&e,(uint8_t)fault);
        assert(!engine_valid(&e) && !wire_encode(&e,frame,sizeof frame));
    }
    /* No acquisition-derived counter may exist before the first sample. */
    engine_init(&e); e.unknown_ms=1;
    assert(!engine_valid(&e) && !wire_encode(&e,frame,sizeof frame));
    engine_init(&e); e.qualified_ms=1;
    assert(!engine_valid(&e) && !wire_encode(&e,frame,sizeof frame));
    engine_init(&e); e.gaps=1; e.missed=1;
    assert(!engine_valid(&e) && !wire_encode(&e,frame,sizeof frame));
    engine_init(&e); e.missed=1;
    assert(!engine_valid(&e) && !wire_encode(&e,frame,sizeof frame));
    puts("PASS: 256 ordered word pairs, qualification, gap, wrap, CRC, faults");
}
