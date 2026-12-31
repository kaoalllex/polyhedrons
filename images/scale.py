"""How close to perfect is each solid of the viewer?  A subjective rating for the main README: 100 points, minus points for everything that is not perfect.

The solids are read from the page (index.html) and measured here; only the author is written down by hand.  Which facts count, and for
how much, is a matter of taste.  The rules are the same for the solids of this project and for those of other authors.

usage: python3 images/scale.py      draws scale-light.svg and scale-dark.svg next to this file and prints the tables of links for the README"""
import ast
import itertools
import json
import math
import os
import re
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
US = 'this project'
SOLIDS = {
    'tetrahedron': 'tetrahedron',
    'csaszar': 'Császár, 1949',
    'szilassi': 'Szilassi, 1977',
    'mizhaev': 'Mizhaev, 2020',
    'rost_vigh': 'Röst and Vígh, 2026',
    'fransys_p1': 'Fransys P1, 2026',
    'fransys_p2': 'Fransys P2, 2026',
    'lab_s1_10_genus6': US,
    'lab_s1_11_genus8': US,
    'lab_s1_12_genus8': US,
    'lab_s1_12_genus10': US,
    'lab_s1_14_genus13': US,
    'lab_s1_14_genus15': US,
    'lab_s1_16_genus17': US,
    'lab_s1_16_genus19': US,
    'lab_s1_16_genus21': US,
    'lab_s1_16_genus21_second_kind': US + ', second kind',
    'lab_s1_18_genus25': US,
    'lab_s1_20_genus34': US,
    'lab_s1_32_genus105': US,
    'lab_s1_12_genus10_no_core': US + ', other shape',
    'fransys_8_torus': 'Fransys, 2026',
    'fransys_8_genus2': 'Fransys, 2026',
    'lab_s6_10_genus2': US,
    'lab_12_genus6_62pairs': US,
    'lab_15_genus17_103pairs_b': US + ', broad foot',
    'lab_15_genus17_103pairs_a': US + ', hourglass',
    'lab_15_genus17_103pairs_c': US + ', T shape',
    'lab_type0_genus3': US,
    'lab_solid_genus3': US + ', dead end',
}
SHAPED = os.path.join(HERE, 'shaped.json')          # thicker shapes of solids that their authors published in a thin one: planes moved, faces and edges the same.  The solids of this project were shaped in the same way
MIRROR = 'csaszar'              # the mirror case: every two of its vertices share an edge, so its vertices count as faces


def taken_off(solid):
    """The points that a solid loses, and the word for each reason, the most important first."""
    off = {'no touch': 30 + round(100 * solid['missing'] / solid['pairs']) if solid['missing'] else 0,          # 30 points at once, because the main condition fails, and 1 point for every percent of the pairs of faces that do not touch
           'edges': round(100 * solid['extra'] / solid['edges']),          # 1 point for every percent of the edges that are extra: two faces need only one common edge
           'no symmetry': 10 if solid['shapes'] == solid['polygons'] else 0,          # all faces are different; in every other solid here equal faces are exchanged by a symmetry
           'thin walls': 0 if solid['thinnest'] >= 1 else 10 if solid['thinnest'] >= .1 else 15}          # the thinnest wall or gap of a model 20 cm across, in mm; a printer needs about 1 mm, a hair has about 0.1 mm
    return {word: lost for word, lost in off.items() if lost}


# ---- the facts
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def minus(a, b): return [x - y for x, y in zip(a, b)]
def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def between_edges(p, q, r, s):
    """The distance of the segments pq and rs."""
    d, e, w = minus(q, p), minus(s, r), minus(p, r)
    a, b, c, f, g = dot(d, d), dot(d, e), dot(d, w), dot(e, e), dot(e, w)
    clamp = lambda x: min(1, max(0, x))
    t = clamp((b * g - c * f) / (a * f - b * b)) if a * f - b * b > 1e-14 * a * f else 0
    u = (b * t + g) / f
    if not 0 <= u <= 1:
        u = clamp(u)
        t = clamp((b * u - c) / a)
    return math.dist([x + t * y for x, y in zip(p, d)], [x + u * y for x, y in zip(r, e)])


def over_face(v, face):
    """The distance of the point v from a flat face if it lies straight above or below it, else infinity."""
    normal = [sum(x) for x in zip(*(cross(a, b) for a, b in zip(face, face[1:] + face[:1])))]
    height = dot(minus(v, face[0]), normal) / dot(normal, normal)
    foot = [x - height * y for x, y in zip(v, normal)]
    i, j = sorted(range(3), key=lambda k: abs(normal[k]))[:2]                   # look along the axis nearest to the normal
    inside = False
    for a, b in zip(face, face[1:] + face[:1]):
        if (a[j] > foot[j]) != (b[j] > foot[j]) and foot[i] < a[i] + (foot[j] - a[j]) * (b[i] - a[i]) / (b[j] - a[j]):
            inside = not inside
    return abs(height) * math.hypot(*normal) if inside else math.inf


def same_shape(p, q):
    """Can the polygon q be laid on p, turned or from behind?"""
    distances = lambda walk: [math.dist(a, b) for a in walk for b in walk]
    return len(p) == len(q) and any(max(abs(x - y) for x, y in zip(distances(p), distances(walk[k:] + walk[:k]))) < 1e-6 * max(distances(p)) for walk in (q, q[::-1]) for k in range(len(q)))


def measure(vertices, faces, mirror):
    """Count the edges and the shapes of the faces, and find the thinnest place: the smallest distance of two edges, or of a vertex and a face, that do not meet."""
    walks = [[v - 1 for v in face] for face in faces]
    sides = {}
    for f, walk in enumerate(walks):
        for edge in zip(walk, walk[1:] + walk[:1]):
            sides.setdefault(frozenset(edge), []).append(f)
    count = len(vertices) if mirror else len(faces)
    common = Counter(map(frozenset, sides if mirror else sides.values()))      # how many edges every two of them share
    holes = (2 - len(vertices) + len(sides) - len(faces)) // 2
    near = [between_edges(*(vertices[v] for v in (*a, *b))) for a, b in itertools.combinations(sides, 2) if not a & b]
    near += [over_face(p, [vertices[v] for v in walk]) for walk in walks for k, p in enumerate(vertices) if k not in walk]
    shapes = []
    for polygon in ([vertices[v] for v in walk] for walk in walks):
        if not any(same_shape(polygon, shape) for shape in shapes):
            shapes.append(polygon)
    across = max(math.dist(a, b) for a, b in itertools.combinations(vertices, 2))
    return {'name': '%d %s, %s' % (count, 'vertices' if mirror else 'faces', '%d hole%s' % (holes, 's' * (holes > 1)) if holes else 'no holes'),
            'shapes': len(shapes), 'polygons': len(faces), 'edges': len(sides), 'extra': sum(common.values()) - len(common), 'pairs': math.comb(count, 2), 'missing': math.comb(count, 2) - len(common), 'thinnest': 200 * min(near) / across}


def corners(planes, links):
    """Vertices and faces of a solid from its planes a x + b y + c z + d = 0 and the neighbours of every face in order."""
    names, faces = {}, []
    for f, around in enumerate(links):
        faces.append([names.setdefault(frozenset((f, a, b)), len(names) + 1) for a, b in zip(around, around[1:] + around[:1])])
    vertices = []
    for p, q, r in names:
        (a, b, c), (u, v, w) = (planes[p][:3], planes[q][:3], planes[r][:3]), (planes[p][3], planes[q][3], planes[r][3])
        det = dot(a, cross(b, c))
        vertices.append([-(u * x + v * y + w * z) / det for x, y, z in zip(cross(b, c), cross(c, a), cross(a, b))])
    return vertices, faces


def solids():
    """All solids, the best first; the partial ones separately."""
    page = open(os.path.join(HERE, '..', 'index.html'), encoding='utf-8').read()
    shaped = json.load(open(SHAPED, encoding='utf-8'))
    out = []
    for id, author in SOLIDS.items():
        entry = page[page.index('\n  %s: {' % id):]

        def read(key):                                                          # a nested list, written as JSON or by hand
            start = re.search(r'\b%s"?: ?\[' % key, entry).end() - 1
            depth = itertools.accumulate((c == '[') - (c == ']') for c in entry[start:])
            return ast.literal_eval(re.sub(r'-?\d+/\d+(?=[,\]])', lambda m: repr(float(Fraction(m[0]))), entry[start:start + next(i for i, d in enumerate(depth) if not d) + 1]))
        solid = {'id': id, 'author': author, 'links': read('links'), **measure(read('vertices'), read('faces'), id == MIRROR)}
        if id in shaped:
            solid['thinnest'] = measure(*corners(**shaped[id]), False)['thinnest']
        solid['off'] = taken_off(solid)
        out.append({**solid, 'points': 100 - sum(solid['off'].values())})
    out.sort(key=lambda solid: (-solid['points'], -solid['thinnest']))
    return [s for s in out if not s['missing']], [s for s in out if s['missing']]


# ---- the picture
THEMES = {'light': ('#257de0', '#f47230', '#e6eaef', '#191919', '#666666'), 'dark': ('#338ced', '#e76624', '#262c36', '#efefef', '#9c9c9c')}      # ours, others, track, ink, second ink
WIDTH, AUTHOR, SHAPES, LEFT, HUNDRED, ROW, BAR, FONT = 840, 128, 326, 342, 130, 26, 14, 'system-ui, -apple-system, &quot;Segoe UI&quot;, sans-serif'

RIGHT = ' text-anchor="end"'
COLUMNS = {'no touch': 570, 'edges': 632, 'no symmetry': 736, 'thin walls': 828}      # the words of taken_off and where their columns end


def picture(theme, full, partial):
    ours, others, track, ink, soft = THEMES[theme]
    text = lambda x, y, s, fill=ink, more='': '<text x="%d" y="%d" fill="%s"%s>%s</text>' % (x, y, fill, more, s)
    out = [text(0, 16, '100 points = perfect', soft), text(SHAPES, 16, 'shapes', soft, RIGHT), '<rect x="%d" y="7" width="10" height="10" rx="2" fill="%s"/>' % (LEFT, ours), text(LEFT + 15, 16, US, soft),
           '<rect x="%d" y="7" width="10" height="10" rx="2" fill="%s"/>' % (LEFT + 96, others), text(LEFT + 111, 16, 'others', soft),
           *(text(x, 16, word, soft, RIGHT) for word, x in COLUMNS.items())]
    y = 26
    for rows in (full, partial):
        if rows is partial:
            out.append(text(0, y + 26, 'Partial solids: some pairs of faces do not touch', soft))
            y += 34
        for solid in rows:
            end, top = HUNDRED * solid['points'] / 100, y + (ROW - BAR) / 2
            out += [text(0, y + 18, solid['name']), text(AUTHOR, y + 18, solid['author'], soft), text(SHAPES, y + 18, '%d of %d' % (solid['shapes'], solid['polygons']), soft, RIGHT),
                    '<rect x="%d" y="%g" width="%d" height="%d" rx="4" fill="%s"/>' % (LEFT, top, HUNDRED, BAR, track),
                    '<path d="M%d %gh%gq4 0 4 4v%dq0 4 -4 4h%gz" fill="%s"/>' % (LEFT, top, end - 4, BAR - 8, 4 - end, ours if solid['author'].startswith(US) else others),
                    text(LEFT + HUNDRED + 10, y + 18, solid['points'], more=' font-weight="600"'),
                    *(text(COLUMNS[word], y + 18, '−%d' % lost, more=RIGHT) for word, lost in solid['off'].items())]
            y += ROW
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="%s" font-size="13" fill="none">\n<title>How close to perfect is each solid? A subjective rating: 100 points minus what is taken off</title>\n%s\n</svg>\n'
            % (WIDTH, y + 6, WIDTH, y + 6, FONT, '\n'.join(out)))


if __name__ == '__main__':
    full, partial = solids()
    for theme in THEMES:
        with open(os.path.join(HERE, 'scale-%s.svg' % theme), 'w', encoding='utf-8') as f:
            f.write(picture(theme, full, partial))
    for title, group in (('Every two faces touch', full), ('Some faces do not touch', partial)):
        print('\n**%s**\n\n| Open in 3D | Papers, pages and files |\n|---|---|' % title)
        for solid in sorted(group, key=lambda solid: ([int(x) for x in re.findall(r'\d+', solid['name'])], re.findall(r'\d+$', solid['author']) or ['9'])):          # by faces, holes, year
            print('| [%s](https://kaoalllex.github.io/polyhedrons/#%s), %s | %s |' % (solid['name'], solid['id'], re.sub(r', \d+$', '', solid['author']), ' · '.join('[%s](%s)' % tuple(link) for link in solid['links'])))
