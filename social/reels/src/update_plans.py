import json, os
from specs import ALL
RAW = 'https://raw.githubusercontent.com/philip822/Test-2/main/social/'
REPO = '/home/claude/test-2/social/'
VOICE = '/home/claude/work/reels/voice/'

def fix_caption(c):
    c = c.replace('Wisch durch 👉 und schreib uns', 'Schreib uns').replace('Wisch durch 👉 und sag uns', 'Sag uns')
    c = c.replace('📌 Speichern für die nächste Trainingsstunde.', '📌 Speichern für die nächste Trainingsstunde – und mit Ton anschauen 🔊')
    return c

def apply(plan_path, folder):
    plan = json.load(open(plan_path))
    n_reel = 0
    for e in plan:
        if e['id'] in ALL:
            e['type'] = 'reel'
            e['assets'] = [RAW + 'reels/' + e['id'] + '.mp4']
            e['alts'] = []
            e['text'] = fix_caption(e['text'])
            e['ready'] = os.path.exists(VOICE + e['id'] + '.mp3')
            n_reel += 1
        else:
            e['ready'] = True
    json.dump(plan, open(plan_path, 'w'), ensure_ascii=False, indent=1)
    print(plan_path, n_reel, 'reels,', sum(1 for e in plan if not e['ready']), 'not ready')

apply(REPO + 'tennis3/plan.json', 'tennis3')
apply(REPO + 'kampagne/plan.json', 'kampagne')
