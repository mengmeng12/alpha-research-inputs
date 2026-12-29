"""Local, development-only export from an audited V2 snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd

FACTORS = [f'F{i:02}' for i in (*range(1, 41), *range(91, 96))]
HORIZONS = ['M', '1', '2', '5', '10', '20', '40', '60']
KEY = ['date', 'ticker']
END = pd.Timestamp('2009-12-31')
FILES = ['features.parquet', 'labels.parquet']


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def load(root):
    v2 = root / 'runs/alpha45_v2'
    metadata = v2 / 'manifest.json'
    meta = json.loads(metadata.read_text())
    audit = meta['source']
    require((audit['start'], audit['end']) == ('1989-01-03', '2017-12-29'), 'export dates')
    require(audit == json.loads((root / 'runs/fre7241_audit_01/manifest.json').read_text()),
            'audit lineage')
    prices = root / 'data/fre7241/prices.parquet'
    dev = v2 / 'dev_scores.parquet'
    months = v2 / 'months.csv'
    checks = {prices: audit['input_sha256'][prices.name],
              dev: meta['outputs'][dev.name], months: meta['outputs'][months.name]}
    for path, expected in checks.items():
        require(digest(path) == expected, 'source checksum failed')
    p = pd.read_parquet(prices, filters=[('date', '<=', END)])
    require(p.index.is_unique and p.index.is_monotonic_increasing and p.columns.is_unique
            and p.index[-1] == END and p.index[0] == pd.Timestamp(audit['start']), 'calendar')
    x = pd.read_parquet(dev, filters=[('date', '<=', END)])
    ref = pd.read_csv(months, parse_dates=['date', 'entry', 'exit'])
    ref = ref[(ref.split == 'dev') & (ref.date <= END) & (ref.factor == 'F15')]
    lineage = {path.name: h for path, h in checks.items()}
    lineage['source_manifest'] = digest(metadata)
    return p, x, ref.set_index('date').sort_index(), lineage, audit['mask']


def attach_sd(p, x):
    """V2 F15 exists iff all 21 daily returns survived the feature mask."""
    i, j = p.index.get_indexer(x.date), p.columns.get_indexer(x.ticker)
    require(i.min() >= 21 and j.min() >= 0, 'missing keys or warm-up')
    r = p.pct_change(fill_method=None).to_numpy()
    windows = r[i[:, None] + np.arange(-20, 1), j[:, None]]
    valid = x.F15.notna().to_numpy()
    np.testing.assert_allclose(-windows[valid].max(axis=1), x.F15[valid], atol=1e-12, rtol=0)
    return x.assign(SD21=np.where(valid, windows.std(axis=1, ddof=1), np.nan),
                    available_at=x.date)


def targets(p, x):
    """Exact exchange sessions. Never shorten a horizon at the split."""
    dates, px = p.index, p.to_numpy()
    ends = np.flatnonzero(~dates.to_period('M').duplicated(keep='last'))
    i, j = dates.get_indexer(x.date), p.columns.get_indexer(x.ticker)
    require(np.isin(i, ends).all() and j.min() >= 0 and i.max()+1 < len(dates), 'formation')
    start = i + 1
    next_end = np.r_[ends, len(dates)][np.searchsorted(ends, i, side='right')]
    blocks = []
    for h in HORIZONS:
        stop = next_end + 1 if h == 'M' else start + int(h)
        good = stop < len(dates)
        exit_time = np.full(len(x), np.datetime64('NaT'), dtype='datetime64[ns]')
        exit_time[good] = dates.values[stop[good]]
        ret = np.full(len(x), np.nan)
        ret[good] = px[stop[good], j[good]] / px[start[good], j[good]] - 1
        blocks.append(x[KEY].assign(horizon=h, entry=dates[start], exit=exit_time,
                                    label_available_at=exit_time, forward_return=ret))
    return pd.concat(blocks, ignore_index=True)


def validate(x, y):
    require(list(x) == KEY + FACTORS + ['SD21', 'available_at'], 'feature fields')
    require(list(y) == KEY + ['horizon','entry','exit','label_available_at','forward_return'],
            'label fields')
    require(not x[KEY].isna().any().any() and not x.duplicated(KEY).any(), 'feature keys')
    require(x.date.between('1990-01-01', END).all() and x.date.is_monotonic_increasing
            and x.available_at.equals(x.date), 'feature times')
    require(x.F15.isna().equals(x.SD21.isna()) and x.SD21.dropna().ge(0).all()
            and not np.isinf(x[FACTORS + ['SD21']].to_numpy()).any(), 'feature values')
    require(not y.duplicated(KEY + ['horizon']).any() and set(y.horizon) == set(HORIZONS)
            and len(y) == len(x)*len(HORIZONS), 'label keys')
    for _, block in y.groupby('horizon', sort=False):
        require(block[KEY].reset_index(drop=True).equals(x[KEY].reset_index(drop=True)),
                'label alignment')
    require((y.date < y.entry).all() and (y.entry <= END).all()
            and ((y.exit > y.entry) | y.exit.isna()).all() and y.exit.dropna().le(END).all()
            and y.label_available_at.equals(y.exit), 'label times')
    require(y.loc[y.exit.isna(), 'forward_return'].isna().all()
            and np.isfinite(y.forward_return.dropna()).all(), 'label values')


def reconcile(x, y, ref):
    m = y.loc[y.horizon == 'M'].merge(x[KEY + ['F15']], on=KEY, validate='one_to_one')
    by_date = m.groupby('date')
    require(len(ref) == 238 and by_date.size().index.equals(ref.index), 'V2 calendar')
    for col in ['entry', 'exit']:
        require(by_date[col].nunique().eq(1).all() and by_date[col].first().equals(ref[col]),
                'V2 timing')
    require(by_date.size().eq(ref.eligible).all(), 'V2 coverage')
    paired = m.dropna(subset=['F15', 'forward_return'])
    groups = paired.groupby('date')
    require(groups.size().eq(ref.pairs).all(), 'V2 F15 coverage')
    ranks = groups[['F15', 'forward_return']].rank(method='average')
    ic = ranks.F15.groupby(paired.date).corr(ranks.forward_return)
    np.testing.assert_allclose(ic, ref.ic, rtol=0, atol=1e-12)
    return float((ic-ref.ic).abs().max())


def verify(folder):
    meta = json.loads((folder/'manifest.json').read_text())
    require(meta['version'] == 'dev_v1', 'version')
    for name in FILES:
        require(digest(folder/name) == meta['sha256'][name], 'output checksum')
    x, y = (pd.read_parquet(folder/name) for name in FILES)
    require([len(x), len(y)] == [meta['rows'][name] for name in FILES], 'rows')
    validate(x, y)
    return meta['rows']


def build(root, out):
    if out.exists():
        raise FileExistsError('Choose a fresh output directory')
    p, x, ref, lineage, mask = load(root)
    x = attach_sd(p, x)
    y = targets(p, x)
    validate(x, y)
    error = reconcile(x, y, ref)
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp) / 'package'
        stage.mkdir()
        for name, frame in zip(FILES, [x, y]):
            frame.to_parquet(stage/name, index=False)
        meta = dict(version='dev_v1', source='FRE 7241 selected course sample, V2 development',
                    source_sha256=lineage, eligibility=mask, start=str(x.date.min().date()),
                    end=str(x.date.max().date()), cutoff=str(END.date()), months=len(ref),
                    units='simple decimal returns, NY session close', factors=FACTORS,
                    controls=['SD21'], horizons=HORIZONS, max_f15_ic_error=error,
                    sha256={name: digest(stage/name) for name in FILES},
                    rows=dict(zip(FILES, [len(x), len(y)])),
                    missing='Unknown feature reason retained. SD21 follows V2 F15 validity. '
                            'Missing exit time means truncated calendar. Otherwise missing price.',
                    feature_missing=x[FACTORS+['SD21']].isna().sum().to_dict(),
                    boundary=y.exit.isna().groupby(y.horizon).sum().to_dict(),
                    missing_prices=(y.exit.notna() & y.forward_return.isna()).groupby(y.horizon).sum().to_dict())
        (stage/'manifest.json').write_text(json.dumps(meta, indent=2))
        verify(stage)
        stage.rename(out)
    return meta['rows'], error


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.verify:
        print(verify(args.out))
    elif args.source:
        print(build(args.source, args.out))
    else:
        parser.error('--source is required to build')
