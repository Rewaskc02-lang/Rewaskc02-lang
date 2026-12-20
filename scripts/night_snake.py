"""Draw a scarf-wearing snake on the public GitHub contribution calendar."""
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.request import Request, urlopen


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if 'data-date' in data and 'data-level' in data:
            self.days[date.fromisoformat(data['data-date'])] = int(data['data-level'])


def calendar_days(html):
    calendar = Calendar()
    calendar.feed(html)
    days = calendar.days
    if not 365 <= len(days) <= 367 or (max(days) - min(days)).days != len(days) - 1:
        raise ValueError('Incomplete GitHub calendar')
    return days


def route(columns, active):
    """Sweep each week once, visiting both extremes with no unnecessary turns."""
    row = 3
    path = [(columns + 1, row), (columns, row)]
    for x in reversed(range(columns)):
        path.append((x, row))
        targets = [y for y in range(7) if (x, y) in active]
        if not targets:
            continue
        for target in sorted({min(targets), max(targets)}, key=lambda y: abs(y - row)):
            while row != target:
                row += 1 if target > row else -1
                path.append((x, row))
    path.extend([(-i, row) for i in range(1, 12)])
    return path


def render(days):
    first = min(days)
    sunday_offset = (first.weekday() + 1) % 7
    cells = {}
    months = {}
    for day in sorted(days):
        col, row = divmod((day - first).days + sunday_offset, 7)
        cells[col, row] = days[day]
        if day.day == 1:
            months[col] = day.strftime('%b')
    columns = col + 1
    width = columns * 18 + 54
    active = {pos for pos, level in cells.items() if level}
    path = route(columns, active)
    first_visit = {}
    for step, pos in enumerate(path):
        first_visit.setdefault(pos, step)
    assert active <= first_visit.keys()
    colors = ['#313b55', '#716c98', '#aa86ad', '#e3a4ad', '#ffdaab']
    # The body follows the same path as the head, delayed one cell per segment.
    period = len(path) + 42
    def percent(step):
        return f'{100 * step / period:.3f}%'

    def center(x, y):
        return 36 + x * 18, 79 + y * 18

    motion = ['0% {transform: translate(1100px, 133px)}']
    for i, pos in enumerate(path):
        x, y = center(*pos)
        motion.append(f'{percent(i+12)} {{transform:translate({x}px,{y}px)}}')
    motion.append('100% {transform:translate(-200px,133px)}')
    style = [
        'text {font: 14px ui-monospace, monospace;fill:#c4bfd9}',
        '.title {font-size:18px;fill:#ffe1bb;font-weight:bold}',
        '@keyframes crawl {' + ''.join(motion) + '}',
        f'.runner {{transform:translate(1100px,0);animation:crawl {period * .105:.3f}s linear infinite}}',
    ]
    for pos in sorted(active):
        step = first_visit[pos] + 12
        style.append(f'@keyframes eat{step} {{0%,{percent(step-1)} {{opacity:1}} '
                     f'{percent(step)},92% {{opacity:0}} 97%,100% {{opacity:1}}}}')
    style.append('@media (prefers-reduced-motion:reduce) {rect, .runner {animation:none!important}}')
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="224" viewBox="0 0 {width} 224">',
        f'<title>Midnight snack — {len(active)} active days, {first} to {max(days)}</title>',
        '<style>' + '\n'.join(style) + '</style>',
        f'<rect width="{width}" height="224" rx="16" fill="#1c243a"/>',
        '<path fill="#ffdaab" d="M39 15a11 11 0 1 0 11 15A12 12 0 0 1 39 15"/>',
        '<path fill="#ffd8ab" d="M49 13l1 4 4 1-4 1-1 4-1-4-4-1 4-1z"/>',
        '<text class="title" x="64" y="33">midnight snack</text>',
        f'<text x="{width-28}" y="32" text-anchor="end">{len(active)} active days · past year</text>',
    ]
    for x, month in months.items():
        if x < columns - 1:
            svg.append(f'<text x="{center(x,0)[0]-7}" y="59">{month}</text>')
    for pos, level in cells.items():
        x, y = center(*pos)
        box = f'x="{x-7}" y="{y-7}" width="14" height="14" rx="3"'
        svg.append(f'<rect {box} fill="{colors[0]}"/>')
        if level:
            step = first_visit[pos] + 12
            svg.append(f'<rect {box} fill="{colors[level]}" '
                       f'style="animation:eat{step} {period * .105:.3f}s linear infinite"/>')
    for index, color in enumerate(colors):
        svg.append(f'<rect x="{width-180+index*17}" y="203" width="11" height="11" rx="2" fill="{color}"/>')
    svg.extend([f'<text x="{width-225}" y="213">less</text>',
                f'<text x="{width-88}" y="213">more</text>'])
    for i in reversed(range(1, 8)):
        size = 15 - i
        color = '#f18580' if i == 1 else '#f9dbb5'
        svg.append(f'<g class="runner" style="animation-delay:{.105*i:.3f}s">'
                   f'<rect x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" rx="4" fill="{color}"/></g>')
    svg.extend(['<g class="runner">',
                '<rect x="-10" y="-9" width="20" height="18" rx="6" fill="#fff0ce"/>',
                '<path fill="#25334b" d="M-7 -4h3v4h-3zM1 -4h3v4H1zM-4 2h5v2h-5z"/>',
                '<path fill="#f19592" d="M-9 1h3v2h-3zM4 1h3v2H4z"/>',
                '</g></svg>'])
    return '\n'.join(svg)


if __name__ == '__main__':
    if len(sys.argv) == 2:
        html = Path(sys.argv[1]).read_text()
    else:
        request = Request('https://github.com/users/Rewaskc02-lang/contributions',
                          headers={'User-Agent': 'Rewaskc02-lang-profile-calendar'})
        with urlopen(request, timeout=30) as response:
            html = response.read().decode()
    print(render(calendar_days(html)))
