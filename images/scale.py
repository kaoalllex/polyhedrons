"""The scale in the main README: how significant is each solid of the viewer, 0 to 100.  Our own rules, the same for every solid.
usage: python3 images/scale.py      writes scale-light.svg and scale-dark.svg next to this file and prints the table of points for the README"""
import os

VIEWER = 'https://kaoalllex.github.io/polyhedrons/#'
US = 'this project'
# Rule: 30 every two faces share exactly one edge, 20 at least one, 10 some pairs do not touch.   First: 30 the first one known with its number of faces, 15 another one.
# After: 20 a series or a field grew out of it, 10 it answered or advanced a wider question.      Size: 10 cannot be smaller, 5 perhaps.      Checks: 10 for decades, 5 since 2026.
ALLOWED = {'Rule': (30, 20, 10), 'First': (30, 15, 0), 'After': (20, 10, 0), 'Size': (10, 5, 0), 'Checks': (10, 5)}
FULL = [
    ('4 faces, no holes', 'tetrahedron', 'tetrahedron', 30, 30, 20, 10, 10),
    ('7 vertices, 1 hole', 'Császár, 1949', 'csaszar', 30, 30, 20, 10, 10),
    ('7 faces, 1 hole', 'Szilassi, 1977', 'szilassi', 30, 30, 20, 10, 10),
    ('8 faces, 3 holes', 'Mizhaev, 2026', 'mizhaev', 20, 30, 20, 10, 5),       # the first in which pairs share several edges
    ('16 faces, 21 holes', US, 'lab_s1_16_genus21', 20, 30, 20, 5, 5),         # the formula for every even number grew out of it
    ('12 faces, 11 holes', 'Fransys P1, 2026', 'fransys_p1', 20, 30, 10, 5, 5),  # the first with more than 8 faces
    ('11 faces, 8 holes', US, 'lab_s1_11_genus8', 20, 30, 10, 5, 5),           # the first odd number above 7
    ('10 faces, 6 holes', US, 'lab_s1_10_genus6', 20, 30, 0, 5, 5),
    ('14 faces, 15 holes', US, 'lab_s1_14_genus15', 20, 30, 0, 5, 5),
    ('8 faces, 3 holes', 'Röst and Vígh, 2026', 'rost_vigh', 20, 15, 0, 10, 5),
    ('12 faces, 11 holes', 'Fransys P2, 2026', 'fransys_p2', 20, 15, 0, 5, 5),
    ('12 faces, 10 holes', US, 'lab_s1_12_genus10', 20, 15, 0, 5, 5),
]
PARTIAL = [
    ('12 faces, 3 holes', US, 'lab_type0_genus3', 10, 0, 10, 0, 5),            # three more holes would answer the strict question
    ('10 faces, 2 holes', US, 'lab_s6_10_genus2', 10, 0, 0, 10, 5),            # the fewest faces for two holes and single edges
    ('12 faces, 3 holes, dead end', US, 'lab_solid_genus3', 10, 0, 0, 0, 5),
    ('8 faces, 2 holes', 'Fransys, 2026', 'fransys_8_genus2', 10, 0, 0, 0, 5),
    ('8 faces, 1 hole', 'Fransys, 2026', 'fransys_8_torus', 10, 0, 0, 0, 5),
]
THEMES = {'light': ('#257de0', '#f47230', '#191919', '#666666', '#c2c2c2'), 'dark': ('#338ced', '#e76624', '#efefef', '#9c9c9c', '#474747')}      # ours, others, ink, second ink, baseline
WIDTH, LEFT, FULL_BAR, ROW, BAR, FONT = 840, 372, 420, 26, 14, 'system-ui, -apple-system, &quot;Segoe UI&quot;, sans-serif'


def picture(theme):
    ours, others, ink, soft, line = THEMES[theme]
    text = lambda x, y, s, fill=ink, more='': '<text x="%d" y="%d" fill="%s"%s>%s</text>' % (x, y, fill, more, s)
    out = ['<rect x="%d" y="7" width="10" height="10" rx="2" fill="%s"/>' % (LEFT, ours), text(LEFT + 16, 16, US, soft),
           '<rect x="%d" y="7" width="10" height="10" rx="2" fill="%s"/>' % (LEFT + 110, others), text(LEFT + 126, 16, 'other authors', soft)]
    y = 30
    for rows in (FULL, PARTIAL):
        if rows is PARTIAL:
            out.append(text(0, y + 26, 'Partial solids: some pairs of faces do not touch', soft))
            y += 34
        out.append('<path d="M%d.5 %dV%d" stroke="%s"/>' % (LEFT - 1, y, y + ROW * len(rows), line))
        for solid, author, _, *points in sorted(rows, key=lambda r: -sum(r[3:])):
            end, top = LEFT + FULL_BAR * sum(points) / 100, y + (ROW - BAR) / 2
            out += [text(0, y + 18, solid), text(196, y + 18, author, soft),
                    '<path d="M%d %gH%gq4 0 4 4v%gq0 4 -4 4H%dz" fill="%s"/>' % (LEFT, top, end - 4, BAR - 8, LEFT, ours if author == US else others),
                    text(end + 7, y + 18, sum(points), more=' font-weight="600"')]
            y += ROW
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="%s" font-size="13" fill="none">\n<title>How significant is each solid, 0 to 100</title>\n%s\n</svg>\n'
            % (WIDTH, y + 6, WIDTH, y + 6, FONT, '\n'.join(out)))


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for row in FULL + PARTIAL:
        assert all(p in allowed for p, allowed in zip(row[3:], ALLOWED.values(), strict=True)), row
    for theme in THEMES:
        with open(os.path.join(here, 'scale-%s.svg' % theme), 'w', encoding='utf-8') as f:
            f.write(picture(theme))
    print('| Solid | By | %s | **Total** |\n|---|---|%s---|' % (' | '.join(ALLOWED), '---|' * len(ALLOWED)))
    for rows in (FULL, PARTIAL):
        for solid, author, model, *points in sorted(rows, key=lambda r: -sum(r[3:])):
            print('| [%s](%s%s) | %s | %s | **%d** |' % (solid, VIEWER, model, author, ' | '.join(map(str, points)), sum(points)))
