"""Strike every vanilla recipe whose result the mod bans as unreal, so that it cannot be crafted at all.

The game will not let a recipe it knows of be absent (advancements name them), so each is overwritten by a recipe
that asks for bedrock, which nobody has; `WorldActions.struck` keeps such recipes out of planning and crafting by
command. The ban itself lives in `world/NaturalWorldRules.java` (the ITEMS set and its prefixes) and the
`forbidden_items` tag; the rules below mirror them, and the GameTest `content_unreal_recipes_struck` fails if the two
ever disagree.

Run from the project root after a build (it reads the vanilla recipes from the patched Minecraft jar):
    python tools/strike-unreal-recipes.py
"""
import io, json, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JAR = os.path.join(ROOT, 'build', 'moddev', 'artifacts', 'minecraft-patched-26.3.0.77.jar')
OUT = os.path.join(ROOT, 'src', 'main', 'resources', 'data', 'minecraft', 'recipe')
RULES = os.path.join(ROOT, 'src', 'main', 'java', 'dev', 'qube', 'spawn_9b5fbb9', 'world', 'NaturalWorldRules.java')
TAG = os.path.join(ROOT, 'src', 'main', 'resources', 'data', 'spawn_9b5fbb9', 'tags', 'item', 'forbidden_items.json')
STUB = {"type": "minecraft:crafting_shapeless", "ingredients": ["minecraft:bedrock"], "result": {"id": "minecraft:stick"}}
# Recipes that are unreal whatever they make: two worn tools fused into one sounder than either.
ALSO = {'repair_item'}


def banned_names():
    src = io.open(RULES, encoding='utf-8').read()
    start = src.index('ITEMS = Set.of(') + len('ITEMS = Set.of(')
    return set(re.findall(r'"([a-z0-9_]+)"', src[start:src.index(');', start)]))


def forbidden_tag():
    return {v['id'] if isinstance(v, dict) else v for v in json.load(io.open(TAG, encoding='utf-8'))['values']}


def prohibited(item, names, tag):
    if item in tag: return True
    ns, _, path = item.partition(':')
    if path.endswith('_spawn_egg') or 'command_block' in path: return True
    if ns != 'minecraft': return False
    if path in names or path.startswith('netherite_') or 'shulker' in path or 'chorus' in path or path.startswith('purpur') \
            or path.startswith('end_stone') or path.endswith('copper_bulb'): return True
    return path in ('splash_potion', 'lingering_potion', 'tipped_arrow')


def result_of(recipe):
    r = recipe.get('result')
    if isinstance(r, str): return r
    if isinstance(r, dict): return r.get('id') or r.get('item')
    return None


def main():
    if not os.path.exists(JAR): sys.exit('build the mod first: ' + JAR + ' is missing')
    names, tag = banned_names(), forbidden_tag()
    written = []
    with zipfile.ZipFile(JAR) as z:
        for entry in z.namelist():
            m = re.match(r'data/minecraft/recipe/([a-z0-9_]+)\.json$', entry)
            if not m: continue
            key = m.group(1); recipe = json.loads(z.read(entry))
            out = result_of(recipe)
            if key not in ALSO and not (out and prohibited(out if ':' in out else 'minecraft:' + out, names, tag)): continue
            path = os.path.join(OUT, key + '.json')
            if os.path.exists(path): continue
            io.open(path, 'w', encoding='utf-8', newline='\n').write(json.dumps(STUB, indent=2) + '\n')
            written.append(key)
    print('struck %d recipes: %s' % (len(written), ', '.join(sorted(written))))


if __name__ == '__main__':
    main()
