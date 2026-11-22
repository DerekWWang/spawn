"""Industrial-Recipes.md for the public reference, from the mod's source: Industry.java (make, passive and burn recipes),
Crews.java (each job's posts, heaviest piece and fires that cannot stop) and Ledger.java (the masses of made pieces).
usage: python recipe-tables.py <industry dir holding Industry.java, Crews.java, Ledger.java> <Industrial-Recipes.md>"""
from pathlib import Path
import math, re, sys

DIR = Path(sys.argv[1])
SOURCE = (DIR / 'Industry.java').read_text(encoding='utf-8')
CREWS = (DIR / 'Crews.java').read_text(encoding='utf-8')
LEDGER = (DIR / 'Ledger.java').read_text(encoding='utf-8')
PAGE = Path(sys.argv[2])
SKILLS = {'C': 'Construction', 'E': 'Engineering', 'S': 'Smithing', 'W': 'Weaving'}
STATIONS = [('workshop', 'Workshop'), ('assembly_yard', 'Assembly yard'), ('niter_bed', 'Nitre bed'), ('powder_mill', 'Powder mill'), ('foundry', 'Foundry'),
            ('chemical_works', 'Chemical works'), ('machine_shop', 'Machine shop'), ('electronics_works', 'Electronics works')]
DEFAULT_CREW = {'assembly_yard': 8, 'workshop': 2, 'powder_mill': 2, 'foundry': 8}


def split(text):
    parts = []; depth = 0; current = ''; quoted = False
    for ch in text:
        if ch == '"': quoted = not quoted
        if not quoted:
            if ch == '(': depth += 1
            elif ch == ')': depth -= 1
            elif ch == ',' and depth == 0: parts.append(current.strip()); current = ''; continue
        current += ch
    if current.strip(): parts.append(current.strip())
    return parts


def ident(token):
    token = token.strip()
    if token.startswith('V+'): return 'minecraft:' + token[2:].strip('"')
    return token.strip('"')


def name(item):
    if item.startswith('vehicle:'): return item[8:].replace('_', ' ') + ' (vehicle)'
    if item.startswith('#'): return 'any ' + item.split(':')[1].replace('_', ' ')
    return item.split(':')[-1].replace('_', ' ').replace('lithography stepper', 'mask aligner').replace('francis turbine', 'water turbine').replace('lead chamber', 'lead chamber sheet')


def bill(token):
    inner = token[token.index('(') + 1:token.rindex(')')]; parts = split(inner)
    return [(ident(parts[i]), int(parts[i + 1])) for i in range(0, len(parts), 2)]


def listing(pairs): return ', '.join(f'{count:,} {name(item)}' for item, count in pairs)


# Masses of made pieces, and which count as pieces.
MASS = {}
for kg, ids in re.findall(r'mass\(([\d.]+),([^)]*)\)', LEDGER):
    for i in re.findall(r'"([^"]+)"', ids): MASS[i.split(':')[-1]] = float(kg)
PIECES = re.search(r'PIECES=Set\.of\(([^)]*)\)', CREWS).group(1)
PIECES = set(re.findall(r'"([^"]+)"', PIECES))
# Gangs: posts with counts and machines, a declared piece, hot loads, and fires that cannot stop.
GANGS = {}
def calls(text):
    for m in re.finditer(r'\b(gang|fire|hot)\("([a-z_]+)",', text):
        depth, i = 1, m.end()
        while depth:
            depth += {'(': 1, ')': -1}.get(text[i], 0); i += 1
        yield m.group(1), m.group(2), ' '.join(text[m.end():i - 1].split())


for kind, key, rest in calls(CREWS):
    posts = []
    for post in re.finditer(r'post\("([^"]+)",(?:(\d+),)?"[^"]*"(?:,"([a-z_]+)")?(?:,"([a-z_]+)")?\)', rest):
        posts.append((post.group(1), int(post.group(2) or 1), post.group(3), post.group(4)))
    head = rest.split('post(')[0]
    piece, what, hours = 0.0, None, 0.0
    if kind == 'fire': hours = float(re.match(r'\s*([\d.]+)', head).group(1))
    else:
        m = re.match(r'\s*([\d.]+),"([^"]+)"', head)
        if m: piece, what = float(m.group(1)), m.group(2)
    GANGS[key] = dict(posts=posts, piece=piece, what=what, hot=kind == 'hot', hours=hours)


def most_lift(kg, hot):
    if kg <= 50: return 1
    ways = []
    if not hot and kg <= 200: ways.append(math.ceil(kg / 50))
    if not hot and kg <= 400: ways.append(math.ceil(kg / 100) + 1)
    if not hot and kg <= 5000: ways.append(3)
    if not hot and kg <= 40000: ways.append(4)
    if kg <= 1000: ways.append(1)
    if kg <= 20000: ways.append(2)
    return max(ways) if ways else 1


recipes = []
for line in SOURCE.splitlines():
    line = line.strip()
    match = re.match(r'(make|passive|burn)\((.*)\);\s*$', line)
    if not match: continue
    kind, args = match.group(1), split(match.group(2))
    if kind == 'burn':
        key, station, output, amount = args[0].strip('"'), args[1].strip('"'), ident(args[2]), int(args[3])
        by = [] if args[4].startswith('Map.of') else bill(args[4])
        recipes.append(dict(key=key, station=station, output=output, amount=amount, by=by, time=f'{float(args[5]):g} days unattended', skill='none', needs=[], inputs=bill(args[6]), crew='', gang=''))
        continue
    if kind == 'passive':
        key, station, output, amount, days, inputs = args[0].strip('"'), args[1].strip('"'), ident(args[2]), int(args[3]), float(args[4]), bill(args[5])
        recipes.append(dict(key=key, station=station, output=output, amount=amount, by=[], time=f'{days:g} days unattended', skill='none', needs=[], inputs=inputs, crew='', gang=''))
        continue
    key, station, output, amount = args[0].strip('"'), args[1].strip('"'), ident(args[2]), int(args[3]); rest = args[4:]; by = []
    if rest[0].startswith('bill('): by = bill(rest[0]); rest = rest[1:]
    hours = float(rest[0]); skill = SKILLS[rest[1]]; minimum = int(rest[2]); inputs = bill(rest[3]); needs = [n.strip('"') for n in rest[4:]]
    crew = DEFAULT_CREW.get(station, 3)
    for need in list(needs):
        if need.startswith('crew:'): crew = int(need[5:]); needs.remove(need)
    shown = []
    for need in needs:
        if need.startswith('electric:'): shown.append(need[9:] + ' kW')
        elif need.startswith('equip:'): shown.append(need[6:].replace('_', ' ').replace('lithography stepper', 'mask aligner'))
        elif need.startswith('firebrick:'): shown.append('furnace stack lined ' + str((int(need[10:]) + 7) // 8) + ' courses')
        elif need.startswith('chimney:'): shown.append(need[8:] + '-high chimney')
        elif need.startswith('lead_chamber:'): shown.append(need[13:] + ' m3 lead chamber')
        elif need == 'blast': shown.append('blast (water wheel or engine)')
        elif need == 'engine': shown.append('blowing engine')
        else: shown.append(need)
    gang = GANGS.get(key, dict(posts=[('hand', 1, None, None)], piece=0.0, what=None, hot=False, hours=0.0))
    piece, what = gang['piece'], gang['what']
    handled = [i for i, _ in inputs] + ([] if output.startswith('vehicle:') else [output])
    for item in handled:
        path = item.split(':')[-1]
        if (':' not in item or item.startswith('spawn_9b5fbb9:')) and path in PIECES and MASS.get(path, 0) > piece: piece, what = MASS[path], path.replace('_', ' ')
    posts = sum(p[1] for p in gang['posts'])
    most = max(crew, posts, most_lift(piece, gang['hot']))
    text = ''
    if key in GANGS:
        text = ', '.join((f'{p[1]} ' + (p[0][:-3] + 'men' if p[0].endswith('man') else p[0] + 's') if p[1] > 1 else p[0]) + (f' (or {p[2].replace("_", " ")})' if p[2] else '') for p in gang['posts'])
    if piece > 50: text += ('; ' if text else '') + f'lifts the {"hot " if gang["hot"] else ""}{what} ({piece:,.0f} kg)'
    if gang['hours']: text += f'; cannot stop ({gang["hours"]:g} h)'
    recipes.append(dict(key=key, station=station, output=output, amount=amount, by=by, time=f'{hours:g}', skill=f'{skill} {minimum}', needs=shown, inputs=inputs, crew=f'up to {most}', gang=text))

out = ['---', 'title: Industrial Recipes', '---', '{% include nav.html %}', '', '# Industrial Recipes', '',
       'Every industrial recipe, generated from the code. Quantities are per batch: kilograms of metal, mineral and chemical, 25 kg sacks of',
       'coal, coke and charcoal, litres of liquid, metres of wire, single bricks, and cubic-metre blocks. Time is man-hours (1,000 ticks of',
       'the game clock each), shared between the hands on the job up to the most shown, or days for a firing that runs by itself once charged.',
       'The gang lists the posts that must be filled at the same moment (the first leads and needs the skill; a machine named in brackets',
       'takes that post over), the heaviest piece the job lifts, and whether its fire can stop. See Gangs on',
       '[Industrial Manufacturing](Industrial-Manufacturing) for the lifting gear and the rules. "Also needs" lists what the site must have',
       'beyond the standing requirements of that kind of works. The recipe id is what `/survival works set <recipe>` takes. A works holds two',
       'batches of each input and draws the rest from stores within 24 blocks.', '']
for station, title in STATIONS:
    rows = [r for r in recipes if r['station'] == station]
    if not rows: continue
    out += [f'## {title}', '', '| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |', '| --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    for r in rows:
        out.append(f"| `{r['key']}` | {r['amount']:,} {name(r['output'])} | {listing(r['inputs'])} | {listing(r['by'])} | {r['time']} | {r['crew']} | {r['gang']} | {r['skill']} | {', '.join(r['needs'])} |")
    out.append('')
PAGE.write_text('\n'.join(out), encoding='utf-8')
print(len(recipes), 'recipes,', len(GANGS), 'gangs')
