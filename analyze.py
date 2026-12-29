"""HISANA 1.1.1 | Recalculate summary statistics from aggregate counts.

Python 3.8+, standard library only. Each row describes the same 302
non-synthetic messages under a different grouped validation split.
"""
from csv import DictReader
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def rows(filename):
    with (ROOT / 'data' / filename).open(encoding='utf-8', newline='') as f:
        return list(DictReader(f))


def metrics(row):
    tp, fn, fp, tn = (row[k] for k in ('tp', 'fn', 'fp', 'tn'))
    if tp + fn != 32 or fp + tn != 270 or min(row.values()) < 0:
        raise ValueError('Unexpected class totals or negative count.')
    found, total = row['flagged_without_url'], row['scams_without_url']
    if not (0 <= found <= total <= 32 and 0 <= tp - found <= 32 - total):
        raise ValueError('Inconsistent URL subgroup counts.')
    return {'Accuracy': (tp + tn) / (tp + fn + fp + tn),
            'Recall': tp / (tp + fn), 'Precision': tp / (tp + fp),
            'F1': 2 * tp / (2 * tp + fp + fn), 'FPR': fp / (fp + tn)}


def chart(r):
    """Two rows of counts, using one square per scam-labeled message."""
    a, n = r['flagged_without_url'], r['scams_without_url']
    b, m = r['tp'] - a, r['tp'] + r['fn'] - n
    ink, muted, teal, amber = '#f3f8ff', '#acc3dc', '#3be0c3', '#ffb370'
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 430" width="1080" height="430">',
           '<title>Scam-labeled messages flagged by URL presence, seed 42</title>',
           '<rect width="1080" height="430" rx="24" fill="#07152c"/>',
           '<g font-family="Inter,Arial,sans-serif">']

    def label(x, y, text, size=20, color=ink, weight=500, anchor='start'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{text}</text>')

    label(40, 48, 'HISANA AI    /    V1.1.1', 19, teal, 700)
    label(1040, 48, 'INTERNAL VALIDATION    /    SEED 42', 17, muted, 600, 'end')
    label(40, 112, f'{n} of {n+m} scam-labeled messages had no link', 43, ink, 700)
    for y, name, hit, count in [(182, 'Without a link', a, n), (258, 'With a link', b, m)]:
        label(40, y+8, name, 22, ink, 600)
        for i in range(count):
            x = 245 + i * 27
            if i < hit:
                svg.append(f'<rect x="{x}" y="{y-13}" width="21" height="26" rx="5" fill="{teal}"/>')
            else:
                svg.append(f'<rect x="{x+1}" y="{y-12}" width="19" height="24" rx="4" fill="none" stroke="{amber}" stroke-width="2"/>')
        label(1040, y+8, f'{hit} / {count}', 25, ink, 700, 'end')
    svg.append('<path d="M40 313 H1040" stroke="#30405b"/>')
    label(40, 360, f'{r["tp"]} flagged', 22, teal, 700)
    label(218, 360, f'{r["fn"]} missed', 22, amber, 700)
    label(1040, 360, 'One square represents one message', 19, muted, 500, 'end')
    label(40, 402, f'Of 270 legitimate messages, {r["fp"]} also triggered an alert.', 20, muted)
    svg.append('</g></svg>')
    (ROOT / 'media' / 'validation.svg').write_text('\n'.join(svg), encoding='utf-8')


def main():
    runs = [{k: int(v) for k, v in r.items()} for r in rows('validation.csv')]
    results = [metrics(r) for r in runs]
    ref = next(r for r in runs if r['seed'] == 42)
    print('Internal validation only | 302 real messages | V1.1.1')
    print('Metric            ' + ''.join(f"{r['seed']:>10}" for r in runs) + '      Mean')
    for metric in results[0]:
        values = [res[metric] for res in results]
        print(f'{metric:<18}' + ''.join(f'{v:10.1%}' for v in values + [mean(values)]))
    print('\nIndicator prevalence (overlapping categories)')
    print(f'{"Feature":<38}{"Scam":>10}{"Legit":>10}{"Gap (pp)":>12}')
    gaps = []
    for row in rows('indicators.csv'):
        scam = int(row['scam']) / (ref['tp'] + ref['fn'])
        legit = int(row['legitimate']) / (ref['tn'] + ref['fp'])
        if not 0 <= scam <= 1 or not 0 <= legit <= 1:
            raise ValueError('Invalid indicator count.')
        gaps.append((100 * (scam - legit), row['feature'], scam, legit))
    for gap, feature, scam, legit in sorted(gaps, reverse=True):
        print(f'{feature:<38}{scam:10.1%}{legit:10.1%}{gap:12.1f}')
    chart(ref)


if __name__ == '__main__':
    main()
