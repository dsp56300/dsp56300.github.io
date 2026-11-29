"""Writes _includes/ol3s-analog-circuit.html: a simplified schematic of the SE-70 distortion,
redrawn from the component list in ol3sdistortion.h (OL-3S source). Not the service manual's drawing."""
import sys
from pathlib import Path

OUT = sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).resolve().parents[2] / '_includes' / 'ol3s-analog-circuit.html')
W, H = 960, 380
WIRE, PART, TEXT, HI = '#777', '#ccc', '#aaa', '#b5e853'
s = []


def wire(*pts):
    s.append('<polyline points="' + ' '.join(f'{x},{y}' for x, y in pts) + f'" fill="none" stroke="{WIRE}" stroke-width="1.5"/>')


def dot(x, y):
    s.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{WIRE}"/>')


def text(x, y, t, anchor='middle', color=TEXT, size=12):
    s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{t}</text>')


def resistor_h(cx, cy, label, above=True):
    s.append(f'<rect x="{cx - 16}" y="{cy - 6}" width="32" height="12" fill="#151515" stroke="{PART}" stroke-width="1.5"/>')
    text(cx, cy - 11 if above else cy + 21, label)


def resistor_v(cx, cy, label):
    s.append(f'<rect x="{cx - 6}" y="{cy - 16}" width="12" height="32" fill="#151515" stroke="{PART}" stroke-width="1.5"/>')
    text(cx + 12, cy + 4, label, 'start')


def cap_h(cx, cy, label):
    s.append(f'<rect x="{cx - 4}" y="{cy - 10}" width="8" height="20" fill="#151515" stroke="none"/>')
    for dx in (-4, 4):
        s.append(f'<line x1="{cx + dx}" x2="{cx + dx}" y1="{cy - 10}" y2="{cy + 10}" stroke="{PART}" stroke-width="2"/>')
    text(cx, cy - 15, label)


def cap_v(cx, cy, label):
    s.append(f'<rect x="{cx - 10}" y="{cy - 4}" width="20" height="8" fill="#151515" stroke="none"/>')
    for dy in (-4, 4):
        s.append(f'<line x1="{cx - 10}" x2="{cx + 10}" y1="{cy + dy}" y2="{cy + dy}" stroke="{PART}" stroke-width="2"/>')
    text(cx + 15, cy + 4, label, 'start')


def ground(x, y):
    for i, w in enumerate((12, 8, 4)):
        s.append(f'<line x1="{x - w}" x2="{x + w}" y1="{y + i * 4}" y2="{y + i * 4}" stroke="{WIRE}" stroke-width="1.5"/>')


def diode(cx, cy, right=True, zener=False, color=HI):
    d = 1 if right else -1
    s.append(f'<polygon points="{cx - 6 * d},{cy - 7} {cx - 6 * d},{cy + 7} {cx + 6 * d},{cy}" fill="{color}" stroke="{color}" stroke-width="1"/>')
    bx = cx + 6 * d
    if zener:
        s.append(f'<polyline points="{bx - 3 * d},{cy - 10} {bx},{cy - 7} {bx},{cy + 7} {bx + 3 * d},{cy + 10}" fill="none" stroke="{color}" stroke-width="2"/>')
    else:
        s.append(f'<line x1="{bx}" x2="{bx}" y1="{cy - 7}" y2="{cy + 7}" stroke="{color}" stroke-width="2"/>')


def switch(cx, cy, label):
    for dx in (-10, 10):
        s.append(f'<circle cx="{cx + dx}" cy="{cy}" r="2.5" fill="#151515" stroke="{PART}" stroke-width="1.5"/>')
    s.append(f'<line x1="{cx - 8}" y1="{cy - 1}" x2="{cx + 9}" y2="{cy - 10}" stroke="{PART}" stroke-width="1.5"/>')
    text(cx, cy - 14, label)


def block(x, y, w, h, lines, color=PART):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#1c1c1c" stroke="{color}" stroke-width="1.5"/>')
    n = len(lines)
    for i, t in enumerate(lines):
        text(x + w / 2, y + h / 2 + 4 + (i - (n - 1) / 2) * 14, t, color=TEXT if color == PART else color)


def opamp(xl, yc, label):
    s.append(f'<polygon points="{xl},{yc - 35} {xl},{yc + 35} {xl + 70},{yc}" fill="#1c1c1c" stroke="{PART}" stroke-width="1.5"/>')
    text(xl + 9, yc - 11, '−', 'middle', PART, 14)
    text(xl + 9, yc + 19, '+', 'middle', PART, 14)
    text(xl + 26, yc + 4, label, 'start', TEXT, 10)


s.append(f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="circuit-title circuit-desc">')
s.append('<title id="circuit-title">The analog distortion of the SE-70, simplified</title>')
s.append('<desc id="circuit-desc">The CSP sends the signal out through a DAC and a 5 kHz low-pass filter into an M5222 VCA, '
         'whose gain a second DAC channel sets through a control amplifier. Two op-amp stages follow: the first clips with a '
         'pair of 1SS302 diodes in its feedback, the second with a back-to-back pair of RD4.7 zener diodes. JFET switches '
         'Q22, Q23 and Q24 change the gain and bring the diodes in or out. The result goes back to the CSP through an ADC.</desc>')

# --- DAC, filters, VCA ---
block(20, 190, 70, 160, ['DAC'])
text(84, 225, 'ch 1', 'end', TEXT, 10)
text(84, 316, 'ch 2', 'end', TEXT, 10)
wire((90, 230), (120, 230))
block(120, 212, 80, 36, ['LPF 5 kHz'])
wire((200, 230), (240, 230))
s.append(f'<polygon points="240,200 240,260 300,245 300,215" fill="#1c1c1c" stroke="{HI}" stroke-width="1.5"/>')
text(270, 190, 'M5222 VCA', 'middle', HI)
wire((90, 320), (120, 320))
block(120, 298, 80, 44, ['gain', 'control'])
wire((200, 320), (270, 320), (270, 252))

# --- stage 1: non-inverting, diode feedback ---
opamp(420, 215, 'IC20a')
wire((300, 230), (420, 230))
A, B = 395, 520
wire((A, 200), (420, 200))
dot(A, 200)
wire((A, 200), (A, 255))          # gain leg to ground (crosses the input wire, not joined)
resistor_v(A, 271, 'R82 1k')
wire((A, 287), (A, 302))
cap_v(A, 306, 'C118 10µ')
wire((A, 310), (A, 330))
ground(A, 330)
wire((490, 215), (B, 215))
dot(B, 215)
wire((A, 200), (A, 60), (B, 60), (B, 215))
resistor_h(457, 60, 'R81 220k')
# Q23 + R77
wire((A, 105), (B, 105))
dot(A, 105); dot(B, 105)
s.append(f'<rect x="{A + 16}" y="99" width="94" height="12" fill="#151515"/>')
wire((A, 105), (415, 105))
switch(425, 105, 'Q23')
wire((435, 105), (464, 105))
resistor_h(480, 105, 'R77 22k')
wire((496, 105), (B, 105))
# Q24 + anti-parallel 1SS302
dot(A, 150); dot(B, 150)
wire((A, 150), (410, 150))
switch(420, 150, 'Q24')
wire((430, 150), (455, 150))
wire((455, 140), (455, 160)); wire((505, 140), (505, 160))
wire((455, 140), (505, 140)); wire((455, 160), (505, 160))
diode(480, 140, right=True)
diode(480, 160, right=False)
wire((505, 150), (B, 150))
text(480, 180, '1SS302 ×2', 'middle', HI, 11)

# --- interstage ---
wire((B, 215), (552, 215))
cap_h(556, 215, 'C64 330n')
wire((560, 215), (594, 215))
resistor_h(610, 215, 'R78 22k', above=False)
C, D = 655, 780
wire((626, 215), (680, 215))
dot(C, 215)

# --- stage 2: inverting, zener feedback ---
opamp(680, 230, 'IC20b')
wire((680, 245), (666, 245), (666, 270))
ground(666, 270)
wire((750, 230), (D, 230))
dot(D, 230)
wire((C, 215), (C, 80), (D, 80), (D, 230))
s.append(f'<rect x="{C + 30}" y="70" width="70" height="20" fill="#151515"/>')
diode(703, 80, right=True, zener=True)
wire((709, 80), (725, 80))
diode(731, 80, right=False, zener=True)
text(717, 64, 'RD4.7 ×2', 'middle', HI, 11)
# R76 47k + R73 470k, Q22 across R73
dot(C, 160); dot(D, 160)
wire((C, 160), (669, 160))
resistor_h(685, 160, 'R76 47k', above=False)
wire((701, 160), (734, 160))
resistor_h(750, 160, 'R73 470k', above=False)
wire((766, 160), (D, 160))
dot(720, 160); dot(772, 160)
wire((720, 160), (720, 128), (736, 128))
switch(746, 128, 'Q22')
wire((756, 128), (772, 128), (772, 160))

# --- back to the CSP ---
wire((D, 230), (850, 230))
block(850, 212, 80, 36, ['ADC'])

text(457, 368, 'stage 1: diode clipper', 'middle', TEXT, 12)
text(717, 368, 'stage 2: zener clipper', 'middle', TEXT, 12)
text(160, 368, 'from the CSP', 'middle', TEXT, 12)
text(890, 280, 'back to', 'middle', TEXT, 12)
text(890, 295, 'the CSP', 'middle', TEXT, 12)
s.append('</svg>')

html = (
    '{%- comment -%}\n'
    'Simplified schematic of the SE-70 analog distortion, redrawn from the component list in ol3sdistortion.h\n'
    '(OL-3S source). Generated: edit .github/scripts/ol3s-analog-circuit.py and run it, not this file.\n'
    '{%- endcomment -%}\n'
    '<figure class="analog-circuit">\n<div class="analog-circuit-scroll">\n' + '\n'.join(s) + '\n</div>\n'
    '</figure>\n'
)
open(OUT, 'w').write(html)
print('wrote', OUT, len(html), 'bytes')
