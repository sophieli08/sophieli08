"""Builds banner.svg. Run: python3 banner/build.py
Everything is embedded, because GitHub won't load outside files from inside an SVG."""
import base64
from pathlib import Path

here = Path(__file__).parent
b64 = lambda f: base64.b64encode((here / f).read_bytes()).decode()
strokes = (here / "strokes.svgfrag").read_text()

H = 250

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" role="img" aria-label="sophie li, handwritten">
<style>
/* each stroke is invisible until its turn: otherwise its round ends show up early as dots */
#pen path {{ opacity: 0; stroke-dasharray: 1 2; stroke-dashoffset: 1; animation: write .15s cubic-bezier(.4,0,.3,1) forwards; }}
.settle {{ opacity: 0; animation: show .5s ease forwards; }}
@keyframes write {{ from {{ opacity: 1; stroke-dashoffset: 1; }} to {{ opacity: 1; stroke-dashoffset: 0; }} }}
@keyframes show {{ to {{ opacity: 1; }} }}
@media (prefers-reduced-motion: reduce) {{
  * {{ animation: none !important; }}
  #pen path {{ opacity: 1; stroke-dashoffset: 0; }}
  .settle {{ opacity: 1; }}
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
<g transform="translate(216 34) scale(.76)"><g mask="url(#pen)"><use href="#name"/></g><use href="#name" class="settle" style="animation-delay:1.81s"/></g>
<rect width="1000" height="{H}" filter="url(#grain)" opacity=".036"/>
</g>
</svg>
'''
(here.parent / "banner.svg").write_text(svg)
print("banner.svg", len(svg) // 1024, "KB")
