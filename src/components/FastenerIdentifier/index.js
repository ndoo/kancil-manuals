import React, {useEffect, useMemo, useState} from 'react';
import Link from '@docusaurus/Link';
import {useHistory, useLocation} from '@docusaurus/router';
import data from '@site/src/data/fasteners.json';
import Icon from './icons';
import {FILTERS, MARKS, NO_LENGTH, search, UNCLEAR} from './match';
import styles from './styles.module.css';

const DRAWINGS = require.context('@site/docs/figures/parts', true, /\.png$/);
const CROP_SIZE = 110;
const CROP_MARGIN = 8;
const PAGE = 20;
const ENOUGH = 20;
const TYPES = ['bolt', 'screw', 'stud', 'nut', 'threaded plug', 'hole plug', 'screw grommet'];
const NUT_HEADS = ['cap', 'wing', 'castle', 'clip', 'weld'];
const HEADS = ['hexagon', 'hexagon flange', 'pan', 'binding', 'pan washer', 'countersunk', 'oval', 'round', 'square', 'headless', 'butterfly', 'knob'];
const WASHERS = ['none', 'spring', 'plate', 'spring and plate'];
const KEYS = [...FILTERS, 'tol', 'model', 'area'];
const NAMES = {
  head: 'head shape',
  drive: 'drive',
  washer: 'washer',
  kind: 'thread type',
  extent: 'full or partial thread',
  d: 'thread diameter',
  p: 'pitch',
  l: 'length',
  tl: 'threaded length',
  od: 'outside diameter',
  mark: 'strength',
  strength: 'strength',
  finish: 'finish',
  material: 'material',
};
const BASIS = {
  number: 'size from the part number',
  series: 'size from the number series',
  catalogue: 'size printed in the catalogue',
  measured: 'size measured',
};
const SHAPE_BASIS = {
  drawing: 'shape read from the drawing',
  listing: "shape from a seller's listing of this number",
  observation: 'shape reported by someone who knows the part',
  series: 'shape from the number series',
};
const DETAIL_BASIS = {
  catalogue: 'from the catalogue',
  manual: 'from the manual',
  measured: 'from a part in hand',
  photo: 'from photographs of parts with this number',
  series: 'from the number series',
};

const WASHER_TEXT = {
  spring: 'spring washer',
  plate: 'plate washer',
  'spring and plate': 'spring and plate washers',
  captive: 'with washer',
  'washer or flange': 'washer or flange under the head',
};

const label = (text) => text.charAt(0).toUpperCase() + text.slice(1);
const values = (key, type) =>
  [...new Set(data.fasteners.filter((f) => !type || f.types.includes(type)).map((f) => f[key]))]
    .filter(Boolean)
    .sort((a, b) => (typeof a === 'number' ? a - b : a.localeCompare(b)));

function Pictures({title, options, value, onChange}) {
  return (
    <fieldset className={styles.group}>
      <legend>{title}</legend>
      <div className={styles.pictures}>
        {options.map((o) => (
          <button
            key={o}
            type="button"
            aria-pressed={value === o}
            className={styles.picture}
            onClick={() => onChange(value === o ? '' : o)}>
            <Icon name={o} />
            <span>{label(o)}</span>
          </button>
        ))}
      </div>
    </fieldset>
  );
}

function Choice({title, options, value, onChange, unit = ''}) {
  return (
    <label className={styles.field}>
      <span>{title}</span>
      <select value={value || ''} onChange={(e) => onChange(e.target.value)}>
        <option value="">Not sure</option>
        {options.map((o) => (
          <option key={o} value={o}>
            {typeof o === 'number' ? `${o}${unit}` : label(o)}
          </option>
        ))}
      </select>
    </label>
  );
}

function Millimetres({title, value, onChange, placeholder}) {
  return (
    <label className={styles.field}>
      <span>{title}</span>
      <input
        type="number"
        inputMode="decimal"
        min="0"
        step="any"
        placeholder={placeholder}
        value={value || ''}
        onChange={(e) => onChange(e.target.value)}
      />
    </label>
  );
}

function describe(f) {
  const size = f.d && (f.kind === 'self-tapping' ? `${f.d} mm` : `M${f.d}`);
  return [
    [size, f.p && f.d && `${f.p}`, f.l && `${f.l}${size ? '' : ' mm long'}`].filter(Boolean).join(' x '),
    f.strength,
    f.head && f.head !== 'other' && `${f.head}${f.type === 'nut' ? '' : ' head'}`,
    f.drive && f.drive !== 'none' && `${f.drive} drive`,
    f.washer && f.washer !== 'none' && WASHER_TEXT[f.washer],
    f.wd && `plain washer about ${f.wd} mm across`,
    f.kind === 'self-tapping' && 'self-tapping',
    f.extent && `${f.extent} thread`,
    f.tip && `${f.tip} tip`,
    f.tl && `${f.tl} mm of thread`,
    f.od && `${f.od} mm across`,
    f.finish,
    f.material,
  ]
    .filter(Boolean)
    .join(', ');
}

function Crop({pn, image, box}) {
  const [x0, y0, x1, y1] = box;
  const width = x1 - x0 + 2 * CROP_MARGIN;
  const height = y1 - y0 + 2 * CROP_MARGIN;
  const scale = CROP_SIZE / Math.max(width, height);
  const asset = DRAWINGS(`./${image}`);
  return (
    <div className={styles.crop} style={{width: width * scale, height: height * scale}}>
      <div
        role="img"
        aria-label={`${pn} in the parts drawing`}
        style={{
          width,
          height,
          transform: `scale(${scale})`,
          transformOrigin: '0 0',
          background: `#fff url("${asset.default ?? asset}") ${CROP_MARGIN - x0}px ${CROP_MARGIN - y0}px no-repeat`,
        }}
      />
    </div>
  );
}

function doubts(f, unknown) {
  const groups = {'Not confirmed': [], 'Not recorded': [], 'May differ': []};
  for (const k of unknown) {
    const have = k === 'mark' ? f.strength : f[k];
    const unclear = ['head', 'washer'].includes(k) && (f.washer === UNCLEAR || (!have && f.crop));
    const title = unclear ? 'Not confirmed' : have && have !== 'captive' ? 'May differ' : 'Not recorded';
    if (!groups[title].includes(NAMES[k])) groups[title].push(NAMES[k]);
  }
  return Object.entries(groups).filter(([, names]) => names.length);
}

function Card({f, uses, unknown}) {
  const figures = [...new Set(uses.map((u) => u.fig))];
  const manuals = [...new Set(figures.flatMap((id) => data.figures[id].manual))];
  const basis = [
    BASIS[f.basis],
    SHAPE_BASIS[f.shapeBasis],
    f.shapeBasis === 'series' && f.extent && 'thread extent from the drawing',
    f.detailBasis &&
      `${[f.finish && 'finish', f.tl && 'threaded length'].filter(Boolean).join(' and ')} ${DETAIL_BASIS[f.detailBasis]}`,
    f.materialBasis && `material ${DETAIL_BASIS[f.materialBasis]}`,
  ].filter(Boolean);
  const paired = [f.spring && ['Spring', f.spring], f.seal && ['Seal or gasket', f.seal]].filter(Boolean);
  return (
    <li className={styles.card}>
      {f.crop && <Crop pn={f.pn} {...f.crop} />}
      <div className={styles.title}>
        <code>{f.pn}</code> <strong>{f.name || label(f.type)}</strong>
      </div>
      <div>{describe(f) || 'No size or shape recorded'}</div>
      {unknown.length > 0 && (
        <div className={styles.unknown}>
          {doubts(f, unknown)
            .map(([title, names]) => `${title}: ${names.join(', ')}`)
            .join('. ')}
        </div>
      )}
      {paired.map(([title, list]) => (
        <div key={title}>
          {title}:{' '}
          {list.map((part, n) => (
            <React.Fragment key={part.pn}>
              {n > 0 && ' or '}
              <code>{part.pn}</code> {part.name}
            </React.Fragment>
          ))}
        </div>
      ))}
      {f.direct && (
        <div>
          Direct substitute: <strong>{f.direct}</strong>
        </div>
      )}
      {f.alternative && (
        <div>
          {f.kind === 'self-tapping' ? 'Alternative that re-cuts the thread' : 'ISO alternative'}: {f.alternative}
        </div>
      )}
      {f.notes && <div>{f.notes}</div>}
      <details open={figures.length <= 3}>
        <summary>
          Used in {figures.length} {figures.length === 1 ? 'drawing' : 'drawings'}
        </summary>
        <ul>
          {uses.map((u, n) => {
            const figure = data.figures[u.fig];
            const about = [
              u.ref && `ref ${u.ref}`,
              u.qty && `qty ${u.qty}`,
              u.market && `may be specific to the ${label(u.market)} market`,
              u.period,
              u.note,
            ].filter(Boolean);
            return (
              <li key={n}>
                <Link to={figure.url}>
                  Fig. {figure.no} {figure.title}
                </Link>
                {figure.model && `, ${figure.model}`}
                {about.length > 0 && <small> ({about.join(', ')})</small>}
              </li>
            );
          })}
        </ul>
      </details>
      {manuals.length > 0 && (
        <details open={figures.length <= 3}>
          <summary>Manual pages for {figures.length === 1 ? 'this assembly' : 'these assemblies'}</summary>
          <ul>
            {manuals.map((id) => (
              <li key={id}>
                <Link to={data.manual[id].url}>{data.manual[id].label}</Link>
              </li>
            ))}
          </ul>
        </details>
      )}
      {basis.length > 0 && <small className={styles.basis}>{label(basis.join('; '))}.</small>}
    </li>
  );
}

function Results({title, note, rows}) {
  const [shown, setShown] = useState(PAGE);
  useEffect(() => setShown(PAGE), [rows]);
  if (!rows.length) return null;
  return (
    <section>
      <h3>
        {title} ({rows.length})
      </h3>
      {note && <p>{note}</p>}
      <ul className={styles.cards}>
        {rows.slice(0, shown).map((r) => (
          <Card key={r.f.pn} {...r} />
        ))}
      </ul>
      {rows.length > shown && (
        <button type="button" className="button button--secondary" onClick={() => setShown(shown + PAGE)}>
          Show {Math.min(PAGE, rows.length - shown)} more
        </button>
      )}
    </section>
  );
}

export default function FastenerIdentifier() {
  const history = useHistory();
  const location = useLocation();
  // The static page has no query string, so the filters are read after it is mounted.
  const [query, setQuery] = useState('');
  useEffect(() => setQuery(location.search), [location.search]);
  const filters = useMemo(() => {
    const params = new URLSearchParams(query);
    return Object.fromEntries(KEYS.map((k) => [k, params.get(k)]).filter(([, v]) => v));
  }, [query]);
  const type = filters.type;

  const write = (next) => {
    const search = new URLSearchParams(Object.entries(next).filter(([, v]) => v)).toString();
    const text = search && `?${search}`;
    setQuery(text);
    history.replace({...location, search: text});
  };
  const set = (key) => (value) => write({...filters, [key]: value});
  const setType = (value) => {
    const {model, area} = filters;
    const keep = !value || NO_LENGTH.includes(value) ? {model, area, d: filters.d, p: filters.p} : filters;
    const next = {...keep, type: value, head: '', mark: '', strength: ''};
    if (value === 'hole plug' || value === 'screw grommet') Object.assign(next, {d: '', p: ''});
    write(value === 'hole plug' || value === 'screw grommet' ? next : {...next, od: ''});
  };

  const {matches, possible, unread, unrecorded} = useMemo(() => search(data, filters), [filters]);
  const threaded = type !== 'hole plug' && type !== 'screw grommet';
  const long = !NO_LENGTH.includes(type);
  const headed = !type || type === 'bolt' || type === 'screw' || type === 'threaded plug';
  // A sparse attribute is offered once enough fasteners carry it, or for a type that has values.
  const offer = (key) =>
    data.fasteners.filter((f) => f[key]).length >= ENOUGH || (type && values(key, type).length > 0);
  const heads = values('head', type);
  const headOptions = (type === 'nut' ? ['hexagon', 'hexagon flange', ...NUT_HEADS, 'round', 'square'] : HEADS).filter(
    (h) => heads.includes(h),
  );
  const any = Object.keys(filters).some((k) => k !== 'tol');

  return (
    <div>
      <div className={styles.form}>
        <Pictures title="What is it?" options={TYPES} value={type} onChange={setType} />
        {(headed || type === 'nut') && headOptions.length > 0 && (
          <Pictures
            title={type === 'nut' ? 'Nut shape' : 'Head shape'}
            options={headOptions}
            value={filters.head}
            onChange={set('head')}
          />
        )}
        {(!type || type === 'bolt' || type === 'screw') && (
          <Pictures title="Washer held on the shank" options={WASHERS} value={filters.washer} onChange={set('washer')} />
        )}
        <div className={styles.fields}>
          {threaded && (
            <>
              <Choice title="Thread diameter" unit=" mm" options={values('d', type)} value={filters.d} onChange={set('d')} />
              <Choice title="Thread pitch" unit=" mm" options={values('p', type)} value={filters.p} onChange={set('p')} />
            </>
          )}
          {long && (
            <>
              <Millimetres title="Length, mm" value={filters.l} onChange={set('l')} />
              <Millimetres title="Length tolerance, ± mm" value={filters.tol} placeholder="2" onChange={set('tol')} />
              {offer('tl') && <Millimetres title="Threaded length, mm" value={filters.tl} onChange={set('tl')} />}
              <Choice title="Full or partial thread" options={['full', 'partial']} value={filters.extent} onChange={set('extent')} />
              {type !== 'stud' && type !== 'threaded plug' && (
                <Choice title="Thread type" options={['machine', 'self-tapping']} value={filters.kind} onChange={set('kind')} />
              )}
            </>
          )}
          {headed && (
            <Choice title="Drive" options={values('drive', type)} value={filters.drive} onChange={set('drive')} />
          )}
          {(!type || type === 'bolt') && (
            <Choice title="Mark on the head" options={Object.keys(MARKS)} value={filters.mark} onChange={set('mark')} />
          )}
          {(type === 'nut' || type === 'stud') && (
            <Choice title="Strength division" options={values('strength', type)} value={filters.strength} onChange={set('strength')} />
          )}
          {!threaded && <Millimetres title="Outside diameter, mm" value={filters.od} onChange={set('od')} />}
          {offer('finish') && (
            <Choice title="Colour or finish" options={values('finish', type)} value={filters.finish} onChange={set('finish')} />
          )}
          {(offer('material') || !threaded) && (
            <Choice title="Material" options={['steel', 'plastic', 'rubber']} value={filters.material} onChange={set('material')} />
          )}
          <Choice title="Car" options={data.models} value={filters.model} onChange={set('model')} />
          <Choice title="Area of the car" options={data.areas} value={filters.area} onChange={set('area')} />
        </div>
        {threaded && (
          <div className={styles.checks}>
            {[
              ['spring', 'Fitted with a spring'],
              ['seal', 'Fitted with a gasket or seal'],
            ].map(([key, text]) => (
              <label key={key}>
                <input type="checkbox" checked={!!filters[key]} onChange={(e) => set(key)(e.target.checked ? '1' : '')} />{' '}
                {text}
              </label>
            ))}
          </div>
        )}
        {any && (
          <button type="button" className="button button--sm button--secondary" onClick={() => write({})}>
            Clear all
          </button>
        )}
      </div>
      <div aria-live="polite">
        {!any && <p>Enter anything you know. {data.fasteners.length} fasteners are listed.</p>}
        {any && !matches.length && !possible.length && !unread.length && (
          <p>No fastener fits all of these. Remove the detail you are least sure of, or widen the length tolerance.</p>
        )}
        {any && !matches.length && possible.length + unread.length > 0 && <p>No fastener has every detail recorded as you entered it.</p>}
      </div>
      <Results title="Matches" rows={matches} />
      <Results
        title="Possible matches"
        note="Nothing recorded rules these out, but at least one detail you entered is not recorded, cannot be read clearly, or may differ."
        rows={possible}
      />
      <Results
        title="No head shape recorded"
        note="Nothing shows the head of these, so the other details and the drawings they are used in are the only guide."
        rows={unread}
      />
      {unrecorded > 0 && (
        <p>
          {unrecorded} more {unrecorded === 1 ? 'fastener has' : 'fasteners have'} none of the entered details recorded.
          Add another detail, such as the type or the area of the car, to list the ones it fits.
        </p>
      )}
    </div>
  );
}
