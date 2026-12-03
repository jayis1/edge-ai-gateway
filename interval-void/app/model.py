# Author: jayis1. SPDX-License-Identifier: MIT
"""Interval Void IV1 model. Sparse checks are necessary bounds, not history proof."""
from functools import lru_cache
from itertools import combinations
FIELDS = ('now samples gaps missed tx_errors raw hold credited seeded fault visits '
          'settings coverage qualified_ms unknown_ms suggestion envelope pair_gaps max_missing holes').split()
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

def analyze(settings):
    history(settings)
    return _analyze(settings)

@lru_cache(maxsize=256)
def _analyze(settings):
    envelope=settings
    gaps=maximum=0
    for a,b in combinations([w for w in range(16) if settings&(1<<w)],2):
        members=interval(a,b)
        missing=(members&~settings).bit_count()
        envelope|=members
        gaps+=bool(missing)
        maximum=max(maximum,missing)
    return envelope,gaps,maximum,envelope&~settings

def interval(a,b):
    """Independent metric definition, rather than firmware submask enumeration."""
    word(a); word(b)
    distance=(a^b).bit_count()
    return sum(1<<w for w in range(16)
               if (a^w).bit_count()+(w^b).bit_count()==distance)

def explain(settings, target):
    """Return every observed endpoint pair containing target in its interval."""
    history(settings); word(target)
    if not settings: return 'empty', ()
    pairs=tuple((a,b) for a,b in combinations([w for w in range(16) if settings&(1<<w)],2)
                if interval(a,b)&(1<<target))
    kind='observed' if settings&(1<<target) else ('hole' if pairs else 'outside')
    return kind,pairs

def route(a,b,via):
    """Deterministic candidate shortest route via a word; not measured motion."""
    require(bool(interval(a,b)&(1<<via)), 'word is outside endpoint interval')
    result=[a]
    for endpoint in (via,b):
        for bit in range(4):
            if (result[-1]^endpoint)&(1<<bit): result.append(result[-1]^(1<<bit))
    return tuple(result)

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
    require(tuple(r[k] for k in ('envelope','pair_gaps','max_missing','holes')) == expected,
            'interval union summary')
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
