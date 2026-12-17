"""Builds banner.svg. Run: python3 banner/build.py
Everything is embedded, because GitHub won't load outside files from inside an SVG."""
import base64
from pathlib import Path

here = Path(__file__).parent
b64 = lambda f: base64.b64encode((here / f).read_bytes()).decode()
strokes = (here / "strokes.svgfrag").read_text()

STAR = ["M9.4,3.2 L11.6,6.8 L17.2,6.5 L13.5,10.7 L15.5,15.8 L10.5,13.8 L6.4,17.2 L6.7,11.5 L2.2,9.1 L7.3,7.3 Z",
        "M11.2,1.8 L12.3,7.5 L18.1,8.5 L13.5,11.6 L13.7,17.3 L9.7,13.6 L4.7,16.1 L6.6,10.8 L3.1,7.1 L8.0,6.5 Z",
        "M11.7,2.2 L12.4,7.6 L17.6,8.9 L13.3,11.6 L14.0,17.2 L9.4,13.6 L4.1,15.2 L6.3,10.7 L3.3,6.7 L8.4,6.8 Z",
        "M9.4,2.7 L11.8,6.7 L17.5,6.8 L13.8,11.0 L15.1,15.9 L10.2,13.7 L5.8,17.1 L6.5,11.6 L2.4,8.4 L7.6,7.3 Z"]
# the homepage star map
MAP = [(28, 84), (76, 36), (124, 88), (168, 46)]
LINES = ["M37,75 Q52,62 66.5,45.5", "M85.5,45 Q102,60 115,78.5", "M133,79.5 Q145.5,66 159,55.5"]

def constellation(t):
    s = 1.8
    out = f'<g transform="translate(640 12)" fill="{t["star"]}">'
    for i, d in enumerate(LINES):
        out += (f'<path class="line" pathLength="1" d="{d}" transform="scale({s})" fill="none" stroke="{t["star"]}" '
                f'stroke-opacity=".6" stroke-width="1" stroke-linecap="round" style="animation-delay:{2.5 + i * .4}s"/>')
    for i, (x, y) in enumerate(MAP):
        out += (f'<g class="pop" style="animation-delay:{2.3 + i * .4}s"><g transform="translate({x * s - 17} {y * s - 17}) scale(1.7)">'
                f'<path class="twinkle" style="animation-delay:{i * .9}s" d="{STAR[i]}"/></g></g>')
    return out + "</g>"

t = dict(star="#93abe3")
H = 250

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" role="img" aria-label="sophie li, handwritten, with a constellation">
<style>
#pen path {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: write .15s cubic-bezier(.4,0,.3,1) forwards; }}
.line {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: write .5s ease forwards; }}
.settle, .pop {{ opacity: 0; animation: show .5s ease forwards; }}
.twinkle {{ animation: twinkle 4s ease-in-out infinite; }}
@keyframes write {{ to {{ stroke-dashoffset: 0; }} }}
@keyframes show {{ to {{ opacity: 1; }} }}
@keyframes twinkle {{ 50% {{ opacity: .4; }} }}
@media (prefers-reduced-motion: reduce) {{
  * {{ animation: none !important; }}
  #pen path, .line {{ stroke-dashoffset: 0; }}
  .settle, .pop {{ opacity: 1; }}
}}
</style>
<defs>
<clipPath id="card"><rect width="1000" height="{H}" rx="20"/></clipPath>
<filter id="grain" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3"/><feColorMatrix values="0 4 0 0 -1.5 0 4 0 0 -1.5 0 4 0 0 -1.5 0 0 0 0 1"/></filter>
<filter id="pen-soft" x="-5%" y="-10%" width="110%" height="120%"><feGaussianBlur stdDeviation="5"/></filter>
{strokes}
<image id="name" href="data:image/png;base64,{b64("name.png")}" width="746" height="240"/>
</defs>
<g clip-path="url(#card)">
<rect width="1000" height="{H}" fill="#fff"/>
<g transform="translate(50 32) scale(.76)"><g mask="url(#pen)"><use href="#name"/></g><use href="#name" class="settle" style="animation-delay:1.81s"/></g>
{constellation(t)}
<rect width="1000" height="{H}" filter="url(#grain)" opacity=".036"/>
</g>
</svg>
'''
(here.parent / "banner.svg").write_text(svg)
print("banner.svg", len(svg) // 1024, "KB")
