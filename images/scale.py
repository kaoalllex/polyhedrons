"""How significant is each solid of the viewer?  A subjective rating from 0 to 100, for the main README.

The algorithm: five facts about a solid, points for each fact, and the sum.  The facts can be checked; which facts count, and for how much, is a matter of taste.
The rules are the same for the solids of this project and for those of other authors.

usage: python3 images/scale.py      draws scale-light.svg and scale-dark.svg next to this file and prints the table for the README"""
import os

RULES = {
    'Rule': {'one edge': 30,        # every two faces share exactly one edge
             'touch': 20,           # every two faces share at least one edge
             'partial': 10},        # some pairs of faces do not touch
    'First': {'first': 30,          # the first known solid with its number of faces
              'another': 15,        # another solid with a known number of faces
              'no': 0},
    'After': {'series': 20,         # a series of solids or a whole field grew out of it
              'question': 10,       # it answered or advanced a wider question
              'no': 0},
    'Size': {'smallest': 10,        # it cannot have fewer holes, or fewer faces for its holes
             'perhaps': 5,          # perhaps it can
             'no': 0},
    'Checks': {'decades': 10,       # known and checked for decades
               'new': 5},           # new in 2026, checked by computer without rounding
}
US = 'this project'
FULL = [
    ('4 faces, no holes', 'tetrahedron', 'tetrahedron', 'one edge', 'first', 'series', 'smallest', 'decades'),
    ('7 vertices, 1 hole', 'Császár, 1949', 'csaszar', 'one edge', 'first', 'series', 'smallest', 'decades'),      # the mirror case: read vertices instead of faces
    ('7 faces, 1 hole', 'Szilassi, 1977', 'szilassi', 'one edge', 'first', 'series', 'smallest', 'decades'),
    ('8 faces, 3 holes', 'Mizhaev, 2026', 'mizhaev', 'touch', 'first', 'series', 'smallest', 'new'),               # the first in which two faces may share several edges
    ('16 faces, 21 holes', US, 'lab_s1_16_genus21', 'touch', 'first', 'series', 'perhaps', 'new'),                 # the formula for every even number of faces grew out of it
    ('12 faces, 11 holes', 'Fransys P1, 2026', 'fransys_p1', 'touch', 'first', 'question', 'perhaps', 'new'),      # more than 8 faces are possible
    ('11 faces, 8 holes', US, 'lab_s1_11_genus8', 'touch', 'first', 'question', 'perhaps', 'new'),                 # an odd number above 7 is possible
    ('10 faces, 6 holes', US, 'lab_s1_10_genus6', 'touch', 'first', 'no', 'perhaps', 'new'),
    ('14 faces, 15 holes', US, 'lab_s1_14_genus15', 'touch', 'first', 'no', 'perhaps', 'new'),
    ('8 faces, 3 holes', 'Röst and Vígh, 2026', 'rost_vigh', 'touch', 'another', 'series', 'smallest', 'new'),        # the formula for every even number of faces begins with it
    ('12 faces, 11 holes', 'Fransys P2, 2026', 'fransys_p2', 'touch', 'another', 'no', 'perhaps', 'new'),
    ('12 faces, 10 holes', US, 'lab_s1_12_genus10', 'touch', 'another', 'no', 'perhaps', 'new'),
]
PARTIAL = [
    ('12 faces, 3 holes', US, 'lab_type0_genus3', 'partial', 'no', 'question', 'no', 'new'),                       # three more holes would answer the strict question about 12 faces
    ('10 faces, 2 holes', US, 'lab_s6_10_genus2', 'partial', 'no', 'no', 'smallest', 'new'),                       # with 2 holes and single edges there are no fewer faces
    ('12 faces, 3 holes, dead end', US, 'lab_solid_genus3', 'partial', 'no', 'no', 'no', 'new'),
    ('8 faces, 2 holes', 'Fransys, 2026', 'fransys_8_genus2', 'partial', 'no', 'no', 'no', 'new'),
    ('8 faces, 1 hole', 'Fransys, 2026', 'fransys_8_torus', 'partial', 'no', 'no', 'no', 'new'),
]


def points(row):
    return [rule[fact] for rule, fact in zip(RULES.values(), row[3:], strict=True)]


def ranked(rows):
    return sorted(((sum(points(row)), row) for row in rows), key=lambda pair: -pair[0])


# ---- the picture
THEMES = {'light': ('#257de0', '#f47230', '#191919', '#666666', '#c2c2c2'), 'dark': ('#338ced', '#e76624', '#efefef', '#9c9c9c', '#474747')}      # ours, others, ink, second ink, baseline
WIDTH, LEFT, HUNDRED, ROW, BAR, FONT = 840, 372, 420, 26, 14, 'system-ui, -apple-system, &quot;Segoe UI&quot;, sans-serif'


def picture(theme):
    ours, others, ink, soft, line = THEMES[theme]
    text = lambda x, y, s, fill=ink, more='': '<text x="%d" y="%d" fill="%s"%s>%s</text>' % (x, y, fill, more, s)
    out = [text(0, 16, 'Subjective rating, 0 to 100', soft), '<rect x="%d" y="7" width="10" height="10" rx="2" fill="%s"/>' % (LEFT, ours), text(LEFT + 16, 16, US, soft),
           '<rect x="%d" y="7" width="10" height="10" rx="2" fill="%s"/>' % (LEFT + 110, others), text(LEFT + 126, 16, 'other authors', soft)]
    y = 30
    for rows in (FULL, PARTIAL):
        if rows is PARTIAL:
            out.append(text(0, y + 26, 'Partial solids: some pairs of faces do not touch', soft))
            y += 34
        out.append('<path d="M%d.5 %dV%d" stroke="%s"/>' % (LEFT - 1, y, y + ROW * len(rows), line))
        for total, (solid, author, *_) in ranked(rows):
            end, top = LEFT + HUNDRED * total / 100, y + (ROW - BAR) / 2
            out += [text(0, y + 18, solid), text(196, y + 18, author, soft),
                    '<path d="M%d %gH%gq4 0 4 4v%gq0 4 -4 4H%dz" fill="%s"/>' % (LEFT, top, end - 4, BAR - 8, LEFT, ours if author == US else others),
                    text(end + 7, y + 18, total, more=' font-weight="600"')]
            y += ROW
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="%s" font-size="13" fill="none">\n<title>How significant is each solid? A subjective rating, 0 to 100</title>\n%s\n</svg>\n'
            % (WIDTH, y + 6, WIDTH, y + 6, FONT, '\n'.join(out)))


if __name__ == '__main__':
    for theme in THEMES:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scale-%s.svg' % theme), 'w', encoding='utf-8') as f:
            f.write(picture(theme))
    print('| Solid | By | %s | **Total** |\n|---|---|%s---|' % (' | '.join(RULES), '---|' * len(RULES)))
    for total, row in ranked(FULL) + ranked(PARTIAL):
        print('| [%s](https://kaoalllex.github.io/polyhedrons/#%s) | %s | %s | **%d** |' % (row[0], row[2], row[1], ' | '.join(map(str, points(row))), total))
