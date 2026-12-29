"""Rebuild the profile images using only Python's standard library."""
from html import escape
from math import cos, pi, sin, tau
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
LINES = (
    "building software across the stack",
    "exploring intelligent systems and computer vision",
    "turning mathematical theory into working code",
    "currently fascinated by quantum computing",
    "probably thinking about space",
)


def svg(width, height, content):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}">\n{content}\n</svg>\n')


def curve(t, offset, modes):
    # Cubic Hermite interpolation. The S command reflects the previous
    # control point, so each sample only needs one incoming tangent.
    segments = 16
    step = 960 // segments
    terms = [(n*pi, a*(1+offset*.05)*cos(n*t+p+offset*n*.125))
             for n, a, p in modes]
    path = ""
    for i in range(segments+1):
        u = i / segments
        y = sum(a*sin(k*u) for k, a in terms)
        dy = sum(a*k*cos(k*u) for k, a in terms) / (3*segments)
        if i == 0:
            path = f'M0 0C{step//3} {round(dy)}'
        else:
            path += f' {i*step-step//3} {round(y-dy)} {i*step} {round(y)}'
            if i < segments:
                path += 'S'
    return path


def banner(animated=True):
    modes = [(2, 20, .3), (3, 16, -.6), (5, 10, .8)]
    parts = ["""<style>
rect{fill:#fff} text{fill:#182734} .blue{stroke:#456e89} .gold{stroke:#967024}
@media(prefers-color-scheme:dark){
rect{fill:#0d1117} text{fill:#f0f6fc} .blue{stroke:#8ca9bc} .gold{stroke:#ceb888}
}
.phone{display:none}
@media(max-width:560px){
.phone{display:inline}.wide{display:none}
.name{transform:translateY(-15px)}
.waves{transform:translateY(184px) scaleY(.73);stroke-width:3.6}
}
</style>
<rect width="960" height="222"/>
<g text-anchor="middle" font-family="Helvetica,Arial,sans-serif">
<text class="name" x="480" y="78" font-family="Georgia,Times New Roman,serif" font-size="79" font-weight="bold" letter-spacing="2">RUHAAN BHARGAV</text>
<g class="phone" font-size="35">
<text x="480" y="105">Software Engineering · Machine Intelligence</text>
<text x="480" y="144">Security · Mathematics</text>
</g>
<text class="wide" x="480" y="117" font-size="25">Software Engineering · Machine Intelligence · Security · Mathematics</text>
</g>
<g class="waves" transform="translate(0 173)" fill="none" stroke-width="2.1">"""]
    for offset, opacity in [(-2, .45), (2, .55), (-1, .75), (1, 1), (0, 1)]:
        color = "gold" if offset == 0 else "blue"
        first = curve(0, offset, modes)
        parts.append(f'<path class="{color}" opacity="{opacity}" d="{first}">')
        if animated:
            frames = [curve(tau*i/64, offset, modes) for i in range(64)]
            values = ";".join(frames+[first])
            parts.append(f'<animate attributeName="d" dur="12s" repeatCount="indefinite" values="{values}"/>')
        parts.append('</path>')
    return svg(960, 222, "\n".join(parts+['</g>']))


def typing():
    # One second to type, four to read. Each line uses its own step count.
    parts = ['''<style>
svg{color:#356383}
@media(prefers-color-scheme:dark){svg{color:#8ca9bc}}
@keyframes type{0%{transform:translateX(0)}4%,100%{transform:translateX(100%)}}
@keyframes show{0%,19.99%{visibility:visible}20%,100%{visibility:hidden}}
@keyframes blink{50%{opacity:0}}
.row{visibility:hidden;animation:show 25s infinite}
.move{transform-box:fill-box;animation:type 25s infinite}
.cursor{animation:blink 1s steps(2) infinite}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.first{visibility:visible}.move{transform:translateX(100%)}.cursor{display:none}}
</style>
<g fill="currentColor" font-family="Courier New,Courier,monospace" font-weight="bold" font-size="20">''']
    for i, line in enumerate(LINES):
        width = len(line)*12
        delay = f'animation-delay:{5*i}s'
        move = f'class="move" style="{delay};animation-timing-function:steps({len(line)})"'
        parts.append(f"""<g class="row {'first' if not i else ''}" transform="translate({(608-width)//2} 0)" style="{delay}">
<clipPath id="line{i}"><rect {move} x="-{width}" width="{width}" height="36"/></clipPath>
<text clip-path="url(#line{i})" y="24" textLength="{width}" lengthAdjust="spacingAndGlyphs">{escape(line)}</text>
<g {move}><rect width="{width}" height="32" fill="none"/><rect class="cursor" width="2" y="7" height="21"/></g>
</g>""")
    return svg(608, 36, "\n".join(parts+['</g>']))


def static_intro():
    return svg(608, 36, f"""<style>
text{{fill:#356383}}
@media(prefers-color-scheme:dark){{text{{fill:#8ca9bc}}}}
</style>
<text x="304" y="24" text-anchor="middle" font-family="Courier New,Courier,monospace"
 font-weight="bold" font-size="20">{escape(LINES[0])}</text>""")


if __name__ == "__main__":
    for name, content in [('wave', banner()), ('still', banner(False)), ('intro', typing()),
                          ('intro-still', static_intro())]:
        (ASSETS / f'{name}.svg').write_text(content, encoding='utf-8')

    badges = []
    x = 0
    for label, width, paper, ink in [
        ("Purdue University", 136, "#ceb888", "#161616"),
        ("Computer Science & Mathematics", 242, "#273745", "#ffffff"),
        ("Class of 2028", 106, "#ceb888", "#161616"),
    ]:
        badges.append(f'<rect x="{x}" width="{width}" height="28" fill="{paper}"/>'
                      f'<text x="{x+width//2}" y="19" font-family="Arial,sans-serif" '
                      f'font-size="14" font-weight="bold" text-anchor="middle" fill="{ink}">{escape(label)}</text>')
        x += width + 4
    (ASSETS / "purdue.svg").write_text(svg(x-4, 28, "\n".join(badges)), encoding="utf-8")
