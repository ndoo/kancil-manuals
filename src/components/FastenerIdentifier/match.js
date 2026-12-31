// A test answers 'yes', 'no' or 'unknown'; 'unknown' keeps a fastener as a possible match.
const YES = 'yes';
const NO = 'no';
const UNKNOWN = 'unknown';

export const UNCLEAR = 'washer or flange';
const NO_THREAD = ['hole plug', 'screw grommet'];
const NO_HEAD = ['stud', ...NO_THREAD];
export const NO_LENGTH = ['nut', ...NO_THREAD];

// Head marks and the strength divisions they stand for, from the manual's page EM-118.
export const MARKS = {
  none: ['4T'],
  4: ['4T'],
  5: ['5T'],
  6: ['6T'],
  7: ['7T'],
  'two lines': ['6T'],
  'three lines': ['7T'],
};

// Heads that are easily taken for each other.
const ALIKE = [
  ['butterfly', 'knob'],
  ['pan', 'pan washer'],
  ['pan', 'binding'],
];
const alike = (have, want) => have !== want && ALIKE.some((pair) => pair.includes(have) && pair.includes(want));

const same = (have, want) => (have ? (have === want ? YES : NO) : UNKNOWN);
const near = (have, want, within) =>
  have ? (Math.abs(have - want) <= within + 1e-6 ? YES : NO) : UNKNOWN;

const TESTS = {
  type: (f, v) => (f.types.includes(v) ? YES : NO),
  // Many drawings show a disc under the head that is either a flange or a washer.
  head: (f, v) =>
    NO_HEAD.includes(f.type)
      ? NO
      : f.washer === UNCLEAR &&
          ((f.head === 'hexagon' && v === 'hexagon flange') || (f.head === 'pan' && v === 'pan'))
        ? UNKNOWN
        : alike(f.head, v)
          ? UNKNOWN
          : same(f.head, v),
  drive: (f, v) => (f.type === 'nut' || NO_HEAD.includes(f.type) ? NO : same(f.drive, v)),
  washer: (f, v) =>
    f.type === 'nut' || NO_HEAD.includes(f.type)
      ? NO
      : f.washer === UNCLEAR || (f.washer === 'captive' && v !== 'none')
        ? UNKNOWN
        : same(f.washer, v),
  kind: (f, v) => (NO_THREAD.includes(f.type) ? NO : same(f.kind, v)),
  // The drawings are schematic, so a shank drawn otherwise does not rule a fastener out.
  extent: (f, v) => (NO_LENGTH.includes(f.type) ? NO : f.extent === v ? YES : UNKNOWN),
  d: (f, v) => (NO_THREAD.includes(f.type) ? NO : near(f.d, +v, 0)),
  p: (f, v) => {
    if (NO_THREAD.includes(f.type) || f.kind === 'self-tapping') return NO;
    const result = near(f.p, +v, 0);
    return result === NO && f.pStandard ? UNKNOWN : result;
  },
  l: (f, v, all) => (NO_LENGTH.includes(f.type) ? NO : near(f.l, +v, +(all.tol || 2))),
  tl: (f, v, all) => (NO_LENGTH.includes(f.type) ? NO : near(f.tl, +v, +(all.tol || 2))),
  od: (f, v) => near(f.od, +v, 1),
  mark: (f, v) => (f.type !== 'bolt' ? NO : f.strength ? (MARKS[v].includes(f.strength) ? YES : NO) : UNKNOWN),
  strength: (f, v) => same(f.strength, v),
  finish: (f, v) => same(f.finish, v),
  material: (f, v) => same(f.material, v),
  spring: (f) => (f.spring ? YES : NO),
  seal: (f) => (f.seal ? YES : NO),
};

export const FILTERS = Object.keys(TESTS);

export function search(data, filters) {
  const active = FILTERS.filter((k) => filters[k]);
  const matches = [];
  const possible = [];
  const unread = [];
  let unrecorded = 0;
  if (!active.length && !filters.model && !filters.area) return {matches, possible, unread, unrecorded};
  for (const f of data.fasteners) {
    const uses = f.uses.filter((u) => {
      const figure = data.figures[u.fig];
      return (
        (!filters.model || !figure.model || figure.model === filters.model) &&
        (!filters.area || figure.area === filters.area)
      );
    });
    if (!uses.length) continue;
    const unknown = [];
    let out = false;
    for (const k of active) {
      const result = TESTS[k](f, filters[k], filters);
      if (result === NO) {
        out = true;
        break;
      }
      if (result === UNKNOWN) unknown.push(k);
    }
    if (out) continue;
    const close = alike(f.head, filters.head);
    if (active.length && unknown.length === active.length && !close) {
      unrecorded += 1;
      continue;
    }
    const off = filters.l && f.l ? Math.abs(f.l - filters.l) : 0;
    const shapeless = !f.head && !f.crop && unknown.includes('head');
    (shapeless ? unread : unknown.length ? possible : matches).push({f, uses, unknown, off, close});
  }
  const order = (a, b) =>
    b.close - a.close ||
    a.unknown.length - b.unknown.length ||
    a.off - b.off ||
    (a.f.d || 99) - (b.f.d || 99) ||
    (a.f.l || 999) - (b.f.l || 999) ||
    a.f.pn.localeCompare(b.f.pn);
  return {matches: matches.sort(order), possible: possible.sort(order), unread: unread.sort(order), unrecorded};
}
