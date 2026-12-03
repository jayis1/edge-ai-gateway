# Author: jayis1. SPDX-License-Identifier: MIT
"""Replay Basis RB1 model. Sparse checks are necessary bounds, not history proof."""
from array import array
from itertools import combinations
FIELDS = ('now samples gaps missed tx_errors raw hold credited seeded fault visits '
          'settings coverage qualified_ms unknown_ms suggestion basis size essential saved').split()
LIMIT = 2**32 - 1
PAIRS = tuple(combinations(range(4),2))
def cells(value):
    word(value)
    return sum(1 << (4*i+((value>>a)&1)+2*((value>>b)&1)) for i,(a,b) in enumerate(PAIRS))

def project(settings):
    history(settings)
    result = 0
    for mask in range(16):
        if settings & (1 << mask): result |= cells(mask)
    return result

def suggest(coverage, raw):
    unknown = [i for i in range(16) if not coverage & (1<<i)]
    if not unknown: return 16
    return min(unknown, key=lambda i: ((i ^ raw).bit_count(), i))

def require(condition, message):
    if not condition: raise ValueError(message)

def history(settings):
    require(type(settings) is int and 0<=settings<65536, 'History must be a 16-bit set')

def word(value):
    require(type(value) is int and 0<=value<16, 'Word must be 0 through 15')

def witnesses(settings):
    history(settings)
    return tuple(tuple(w for w in range(16) if settings&(1<<w) and cells(w)&(1<<i))
                 for i in range(24))

_catalog = None
def catalog():
    global _catalog
    if _catalog is not None: return _catalog
    # Desktop-only subset lattice DP; the MCU uses bounded depth-first search.
    # Publish only a completed catalog, never partially initialized results.
    coverage=array('I',[0])*65536
    best=array('H',range(65536))
    required=array('H',[0])*65536
    single=tuple(cells(w) for w in range(16))
    for h in range(1,65536):
        low=h&-h
        coverage[h]=coverage[h^low]|single[low.bit_length()-1]
        remaining=h
        while remaining:
            bit=remaining&-remaining; remaining^=bit
            sub=h^bit
            if coverage[sub]!=coverage[h]:
                required[h]|=bit
            else:
                candidate=best[sub]
                if (candidate.bit_count(),candidate)<(best[h].bit_count(),best[h]):
                    best[h]=candidate
    _catalog=(best,required)
    return _catalog

def analyze(settings):
    history(settings)
    best,required=catalog()
    basis=best[settings]; size=basis.bit_count()
    return (basis,size,required[settings],settings.bit_count()-size)

def validate(r):
    require(set(r) == set(FIELDS), 'schema')
    require(all(type(v) is int and 0 <= v <= LIMIT for v in r.values()), 'uint32 range')
    require(r['raw'] < 16 and r['settings'] < 65536, 'mask range')
    require(r['hold'] <= 100 and r['fault'] <= 4, 'hold/fault range')
    require(r['credited'] in (0,1) and r['seeded'] in (0,1), 'boolean range')
    require(r['coverage'] == project(r['settings']), 'relation projection')
    require(r['credited'] == int(r['hold'] == 100), 'qualification endpoint')
    require(not r['credited'] or r['settings'] & (1 << r['raw']), 'missing active credit')
    require(r['visits'] >= r['settings'].bit_count(), 'settings without visits')
    require(bool(r['visits']) == bool(r['settings']), 'empty visits')
    require(r['gaps'] <= r['missed'], 'gap accounting')
    require(r['suggestion'] == suggest(r['settings'], r['raw']), 'suggestion')
    expected=analyze(r['settings'])
    require(tuple(r[k] for k in ('basis','size','essential','saved')) == expected,
            'minimum replay summary')
    if not r['seeded']:
        require(not any(r[f] for f in ('samples','hold','visits','qualified_ms','unknown_ms','gaps','missed')), 'unseeded evidence')
    else:
        require(r['samples'] >= 1, 'seed without sample')
        require(r['unknown_ms'] + r['qualified_ms'] + r['gaps'] == r['samples']-1, 'interval conservation')
        require(r['visits'] * 100 <= r['unknown_ms'], 'visit qualification budget')

def transition(a,b):
    dt = (b['now'] - a['now']) & LIMIT
    require(0 < dt < 2**31, 'timestamp rollback or contradictory duplicate')
    counters = ('samples','gaps','missed','tx_errors','visits','qualified_ms','unknown_ms')
    for key in counters: require(b[key] >= a[key], 'counter rollback: '+key)
    require(b['settings'] | a['settings'] == b['settings'], 'disappearing setting')
    require(not a['fault'] or b['fault'] == a['fault'], 'changed terminal cause')
    ds = b['samples'] - a['samples']
    dg = b['gaps'] - a['gaps']
    dv = b['visits'] - a['visits']
    require(ds + b['missed'] - a['missed'] <= dt, 'sampling faster than time')
    require(dg <= ds, 'gap without acquisition')
    if dg:
        # At least one acquired endpoint resets qualification; only remaining
        # acquired endpoints could contribute to the final hold window.
        require(b['hold'] <= min(100,ds-dg), 'qualification retained across gap')
    new = b['settings'] & ~a['settings']
    require(new.bit_count() <= dv, 'new settings without visits')
    require(dv * 100 <= ds + a['hold'], 'insufficient qualification time')
    if not ds or a['fault']:
        for key in FIELDS:
            if key not in ('now','tx_errors','fault'):
                require(b[key] == a[key], 'frozen acquisition changed: '+key)
    elif not dg and a['seeded']:
        require(b['hold'] <= min(100,a['hold']+ds), 'hold growth')
        if a['raw'] != b['raw']:
            require(b['hold'] <= ds-1, 'changed word qualified too soon')
    if dv == 0:
        require(b['settings'] == a['settings'], 'credit without visit')
    if ds == 1 and a['seeded'] and not a['fault']:
        # An adjacent acquired endpoint has no hidden visit to another word.
        changed = a['raw'] != b['raw']
        hold = 0 if dg or changed else min(100,a['hold']+1)
        visit = int(not dg and not changed and a['hold']==99)
        settings = a['settings'] | ((1<<b['raw']) if visit else 0)
        qualified = int(not dg and not changed and a['hold']==100)
        require(b['hold']==hold and b['credited']==int(hold==100), 'exact qualification')
        require(dv==visit and b['settings']==settings, 'exact visit attribution')
        require(b['qualified_ms']-a['qualified_ms']==qualified, 'exact settled interval')
        require(b['unknown_ms']-a['unknown_ms']==(0 if dg else 1-qualified), 'exact unknown interval')
    if not b['fault']:
        require(ds + b['missed']-a['missed'] == dt, 'unreported live acquisition')

class Session:
    def __init__(self, provenance):
        self.provenance = provenance
        self.rows = []
        self.total = 0
        self.error = ''
    def accept(self,row):
        if self.error: raise ValueError(self.error)
        try:
            validate(row)
            if self.rows:
                if row == self.rows[-1]: return False
                transition(self.rows[-1],row)
        except ValueError as exc:
            self.error = str(exc)
            raise
        self.rows.append(dict(row))
        self.rows = self.rows[-2000:]
        self.total += 1
        return True
