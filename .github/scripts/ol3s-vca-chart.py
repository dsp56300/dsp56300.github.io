#!/usr/bin/env python3
"""Writes _includes/ol3s-vca-chart.html: the distortion curve of the SE-70's M5222 VCA.

    python3 .github/scripts/ol3s-vca-chart.py [path/to/ol3sdistortiondata.h]

The curve is the row of kVcaLut (measured on the real unit, 101 x 101) at the operating point the
plugin uses (ol3sdistortion.h: kRefRow = 100 * kVcaCtrlBias / -0.15, row 44); its columns span the
VCA input from -1.7 to +1.7 V. By default the data file is read from a private_gearmulator2
checkout next to this repository.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else \
    ROOT.parent / 'private_gearmulator2/source/ronaldo/ol3s/ol3sLib/ol3sdistortiondata.h'
OUT = ROOT / '_includes' / 'ol3s-vca-chart.html'

text = DATA.read_text()
start = text.index('kVcaLut[10201] = {')
body = text[start + len('kVcaLut[10201] = {'):text.index('};', start)]
lut = [float(v) for v in re.findall(r'-?[\d.]+(?:E[-+]?\d+)?', body)]
assert len(lut) == 10201

K_CTRL_BIAS = -2.18798 / 27.0 + 0.015
ROW = int(100.0 * K_CTRL_BIAS / -0.15)
curve = [(-1.7 + c * 3.4 / 100, lut[ROW * 101 + c]) for c in range(101)]

# Small-signal slope around the zero crossing, for the undistorted reference line
mid = [p for p in curve if abs(p[0]) < 0.25]
n = len(mid)
mx = sum(x for x, _ in mid) / n
my = sum(y for _, y in mid) / n
slope = sum((x - mx) * (y - my) for x, y in mid) / sum((x - mx) ** 2 for x, _ in mid)
offset = my - slope * mx

W, H = 560, 420
X0, X1, Y0, Y1 = 64, 540, 16, 360
XMIN, XMAX, YMIN, YMAX = -1.7, 1.7, -2.5, 2.5
SURFACE, GRID, AXIS, MUTED, REF = '#151515', '#2a2a2a', '#444', '#999', '#666'
LINE = '#6fa82a'   # validated against the dark surface


def px(x):
    return X0 + (x - XMIN) / (XMAX - XMIN) * (X1 - X0)


def py(y):
    return Y1 - (y - YMIN) / (YMAX - YMIN) * (Y1 - Y0)


s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="vca-chart-title vca-chart-desc">',
     '<title id="vca-chart-title">Distortion curve of the M5222 VCA in the SE-70, measured</title>',
     '<desc id="vca-chart-desc">Output against input of the VCA at the operating point of the SE-70, from -1.7 to +1.7 V. '
     'Compared with a straight line, the positive half bends over gradually, from about 1.4 V out at the top, while the '
     'negative half flattens at about -0.9 V.</desc>',
     f'<clipPath id="vca-chart-plot"><rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}"/></clipPath>']

for v in (-2, -1, 0, 1, 2):
    y = py(v)
    s.append(f'<line x1="{X0}" x2="{X1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{AXIS if v == 0 else GRID}" stroke-width="1"/>')
    s.append(f'<text x="{X0 - 8}" y="{y + 4.5:.1f}" text-anchor="end" fill="{MUTED}" font-size="14">{v:+d} V</text>'.replace('+0', '0'))
for v in (-1.5, -1, -0.5, 0, 0.5, 1, 1.5):
    x = px(v)
    s.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{Y0}" y2="{Y1}" stroke="{AXIS if v == 0 else GRID}" stroke-width="1"/>')
    label = f'{v:g}'.replace('-', '−')
    s.append(f'<text x="{x:.1f}" y="{Y1 + 20}" text-anchor="middle" fill="{MUTED}" font-size="14">{label}</text>')
s.append(f'<text x="{(X0 + X1) / 2:.1f}" y="{H - 6}" text-anchor="middle" fill="{MUTED}" font-size="14">VCA input (V)</text>')

# undistorted reference: a thin grey straight line through the zero crossing
s.append(f'<line x1="{px(XMIN):.1f}" y1="{py(slope * XMIN + offset):.1f}" x2="{px(XMAX):.1f}" '
         f'y2="{py(slope * XMAX + offset):.1f}" stroke="{REF}" stroke-width="1" clip-path="url(#vca-chart-plot)"/>')
# beside the reference line's upper end, above-left of it
s.append(f'<text x="{px(1.2):.1f}" y="{py(slope * 1.2 + offset) - 10:.1f}" text-anchor="end" fill="{MUTED}" font-size="14">undistorted</text>')

# the measured curve
pts = ' '.join(f'{px(x):.1f},{py(y):.1f}' for x, y in curve)
s.append(f'<polyline points="{pts}" fill="none" stroke="{LINE}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
for x, y in curve[::5]:
    s.append(f'<circle cx="{px(x):.1f}" cy="{py(y):.1f}" r="7" fill="transparent">'
             f'<title>{x:+.2f} V in, {y:+.2f} V out</title></circle>')
# under the measured curve's right end, clear of the reference line's label above it
s.append(f'<text x="{px(1.65):.1f}" y="{py(0.45):.1f}" text-anchor="end" fill="#ccc" font-size="14">M5222, measured</text>')
s.append('</svg>')

html = (
    '{%- comment -%}\n'
    'Generated from kVcaLut in ol3sdistortiondata.h (OL-3S source): edit .github/scripts/ol3s-vca-chart.py and\n'
    'run it, not this file.\n'
    '{%- endcomment -%}\n'
    '<figure class="analog-chart">\n' + '\n'.join(s) + '\n'
    '<figcaption>Distortion curve of the M5222 VCA we measured in the SE-70</figcaption>\n'
    '</figure>\n'
)
OUT.write_text(html)
print(f'wrote {OUT} ({len(html)} bytes), row {ROW}, small-signal gain {slope:.2f}')
