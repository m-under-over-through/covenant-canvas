#!/usr/bin/env python3
"""Read a Covenant Canvas text file (.canvas.md) and build its printable page.

    python3 build_canvas.py service.canvas.md            # reading + write service.html
    python3 build_canvas.py service.canvas.md --check    # reading only
    python3 build_canvas.py --blank -o canvas.html       # an empty canvas to print
    python3 build_canvas.py service.canvas.md -o out.html

The page is built at any stage, even from a nearly empty file. The reading that is
printed is material for the next questions in the conversation. It is never a gate:
nothing here should stop a session or be read out to the founder as a checklist.
Standard library only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

MARK = re.compile(r'\s*\((model|check|guess|aim)\)\s*$', re.I)
START_KEYS = ('what', 'pays', 'steers', 'goal')
AGENT_KEYS = ('agents', 'remove', 'keep')
LAYERS = {'business': 'business', 'the business': 'business', 'algorithm': 'algorithms', 'algorithms': 'algorithms',
          'the algorithms': 'algorithms', 'agent': 'agents', 'agents': 'agents', 'ai agents': 'agents', 'ai': 'agents'}
NAMES = ['No hidden agendas', 'You stay in charge', 'We win when you do', 'Kind by design', 'Your memory is yours']


def val(text):
    """'some text (model)' -> {'text': 'some text', 'mark': 'model'}"""
    text = text.strip()
    m = MARK.search(text)
    mark = None
    if m:
        mark = m.group(1).lower()
        text = text[:m.start()].strip()
    return {'text': text, 'mark': mark} if text else None


def parse(src):
    d = {'meta': {}, 'start': {}, 'agents': {}, 'promises': [dict(changes=[]) for _ in range(5)], 'moves': [], 'questions': []}
    notes = []
    sec, pi = 'meta', None
    for n, raw in enumerate(src.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith('<!--'):
            continue
        if line.startswith('# ') and not d['meta'].get('service'):
            d['meta']['service'] = line[2:].strip()
            continue
        if line.startswith('## '):
            h = line[3:].strip().lower()
            pm = re.match(r'promise\s*([1-5])', h)
            if pm:
                sec, pi = 'promise', int(pm.group(1)) - 1
            elif h.startswith('where we start'):
                sec = 'start'
            elif h.startswith('people and agents') or h.startswith('role of agents'):
                sec = 'agents'
            elif h.startswith('moves') or h.startswith('three moves'):
                sec = 'moves'
            elif h.startswith('open questions') or h.startswith('parking'):
                sec = 'questions'
            else:
                sec = 'other'  # session log, next session, notes: kept in the file, not on the page
            continue
        if sec == 'other':
            continue
        if line.startswith('- '):
            parts = [p.strip() for p in line[2:].split('|')]
            if sec == 'promise':
                if len(parts) >= 2 and parts[0].lower() in LAYERS:
                    v = val(' | '.join(parts[1:]))
                    if v:
                        v['layer'] = LAYERS[parts[0].lower()]
                        d['promises'][pi]['changes'].append(v)
                else:
                    v = val(line[2:])
                    if v:
                        v['layer'] = ''
                        d['promises'][pi]['changes'].append(v)
                        notes.append(f'line {n}: a change with no layer (business, algorithms or agents). Fine if it truly spans all three.')
            elif sec == 'moves':
                day = re.sub(r'\D', '', parts[0]) if parts else ''
                rest = parts[1:] if day else parts
                mv = {'day': day or None, 'what': val(rest[0]) if len(rest) > 0 else None,
                      'owner': val(rest[1]) if len(rest) > 1 else None, 'measure': val(rest[2]) if len(rest) > 2 else None}
                d['moves'].append(mv)
            elif sec == 'questions':
                v = val(parts[0])
                if v:
                    d['questions'].append({'text': v['text'], 'who': parts[1] if len(parts) > 1 else ''})
            continue
        m = re.match(r'([A-Za-z_ ]+?)\s*:\s*(.*)$', line)
        if not m:
            notes.append(f'line {n}: not read ("{line[:40]}"). Use "key: text" or "- item".')
            continue
        key, text = m.group(1).strip().lower(), m.group(2).strip()
        if sec == 'meta':
            if key in ('team', 'date', 'round', 'service'):
                d['meta'][key] = text
        elif sec == 'start' and key in START_KEYS:
            d['start'][key] = join(d['start'].get(key), val(text))
        elif sec == 'agents' and key in AGENT_KEYS:
            d['agents'][key] = join(d['agents'].get(key), val(text))
        elif sec == 'promise':
            p = d['promises'][pi]
            if key == 'words':
                p['words'] = join(p.get('words'), val(text))
            elif key == 'pays':
                p['pays'] = join(p.get('pays'), val(text))
            elif key in ('score', 'aim'):
                parts = [x.strip() for x in text.split('|', 1)]
                num = re.match(r'[0-3]$', parts[0])
                if parts[0] and not num:
                    notes.append(f'line {n}: {key} should be 0, 1, 2 or 3.')
                if num:
                    p[key] = int(parts[0])
                if key == 'score' and len(parts) > 1:
                    p['evidence'] = val(parts[1])
            elif key == 'measure':
                parts = [x.strip() for x in text.split('|')]
                v = val(parts[0])
                if v:
                    lm = MARK.search(parts[-1]) if len(parts) > 1 else None
                    if lm:
                        v['mark'] = v['mark'] or lm.group(1).lower()
                        parts[-1] = parts[-1][:lm.start()].strip()
                    last = parts[-1].lower() if len(parts) > 1 else ''
                    mode = last if last in ('publish', 'track') else ''
                    mid = parts[1:-1] if mode else parts[1:]
                    tm = MARK.search(mid[-1]) if mid else None
                    if tm:
                        v['mark'] = v['mark'] or tm.group(1).lower()
                        mid[-1] = mid[-1][:tm.start()].strip()
                    v['target'] = ' | '.join(mid)
                    v['mode'] = mode
                    p['measure'] = v
            else:
                notes.append(f'line {n}: "{key}" is not a field of a promise (words, score, aim, measure, pays, or "- layer | change").')
        else:
            notes.append(f'line {n}: "{key}" not expected here.')
    return d, notes


def join(a, b):
    if not b:
        return a
    if not a:
        return b
    return {'text': a['text'] + ' ' + b['text'], 'mark': a['mark'] or b['mark']}


def reading(d):
    """What a facilitator would notice. Returns (lines, stats)."""
    out, filled, total = [], 0, 0
    marks = {'model': [], 'check': [], 'guess': [], 'aim': []}

    def note(v, label):
        if v and v.get('mark') in marks:
            marks[v['mark']].append(label)

    def see(v, label):
        nonlocal filled, total
        total += 1
        if v and v.get('text'):
            filled += 1
            note(v, label)
            return True
        return False

    open_ = []
    for k, lab in zip(START_KEYS, ('what we do and for whom', 'who pays', 'the number that steers the company', 'the one real-world goal')):
        if not see(d['start'].get(k), lab):
            open_.append(lab)
    for k, lab in zip(AGENT_KEYS, ('the role of AI agents', 'frustrating friction to remove', 'fruitful friction to keep')):
        if not see(d['agents'].get(k), lab):
            open_.append(lab)
    scores, untouched = [], []
    for i, p in enumerate(d['promises']):
        nm = f'promise {i + 1} ({NAMES[i]})'
        has = bool(p.get('words') or p['changes'] or p.get('measure') or p.get('pays') or p.get('score') is not None)
        see(p.get('words'), nm + ' words')
        total += 1
        if p['changes']:
            filled += 1
            for c in p['changes']:
                note(c, nm + ' change')
        see(p.get('measure'), nm + ' measure')
        see(p.get('pays'), nm + ' how it pays')
        total += 1
        if p.get('score') is not None:
            filled += 1
            scores.append((p['score'], i))
            ev = p.get('evidence')
            note(ev, nm + ' score')
            if p['score'] >= 2 and not (ev and ev.get('text')):
                out.append(f'- {nm}: scored {p["score"]} with nothing written that shows it.')
            if p['score'] == 3 and not (p.get('measure') and p['measure'].get('mode') == 'publish'):
                out.append(f'- {nm}: scored 3 (Shown) but no published number is named.')
            if p.get('aim') is not None and p['aim'] < p['score']:
                out.append(f'- {nm}: the 90-day aim is below today\'s score.')
        if not has:
            untouched.append(nm)
    if scores:
        lo = min(s for s, _ in scores)
        low = [f'promise {i + 1}' for s, i in scores if s == lo]
        out.append(f'- Lowest today ({lo}): ' + ', '.join(low) + '.' + (' A tie: ask which they would move first.' if len(low) > 2 else ''))
    nm_moves = [m for m in d['moves'] if m.get('what')]
    total += 3
    filled += min(3, len(nm_moves))
    for m in nm_moves:
        for k in ('what', 'owner', 'measure'):
            note(m.get(k), 'a move')
    if len(d['meta'].get('team', '')) > 30:
        out.append('- The team line is longer than about 30 characters and will be set very small. Shorten it.')
    head = [f'{filled} of {total} fields have something in them.']
    if marks['model']:
        ms = marks['model']
        head.append(f'{len(ms)} suggested by the model and not yet confirmed: ' + '; '.join(ms[:6]) + ('...' if len(ms) > 6 else '') + '.')
    for k, lab in (('check', 'to check with the team'), ('guess', 'a guess'), ('aim', 'an aim, not yet true')):
        if marks[k]:
            head.append(f'{len(marks[k])} marked as {lab}.')
    if untouched:
        out.append('- Not touched yet: ' + ', '.join(untouched) + '. Fine to leave for a next session.')
    if open_:
        out.append('- Open in "where we start" and "role of agents": ' + ', '.join(open_) + '.')
    if d['questions']:
        out.append(f'- {len(d["questions"])} open question(s) in the parking lot.')
    return head + out, {'filled': filled, 'total': total, 'model': len(marks['model']), 'check': len(marks['check'])}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('file', nargs='?')
    ap.add_argument('--check', action='store_true', help='print the reading, do not write the page')
    ap.add_argument('--blank', action='store_true', help='write an empty canvas')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    tpl = Path(__file__).resolve().parent.parent / 'assets' / 'canvas.html'
    if a.blank:
        out = Path(a.out or 'covenant-canvas-blank.html')
        out.write_text(tpl.read_text(encoding='utf-8'), encoding='utf-8')
        print(f'Blank canvas written to {out}')
        return
    if not a.file:
        ap.error('give a .canvas.md file, or --blank')
    src = Path(a.file)
    d, notes = parse(src.read_text(encoding='utf-8'))
    lines, stats = reading(d)
    d['stats'] = stats
    if notes:
        print('Lines to fix in the file:')
        for n in notes:
            print('  ' + n)
        print()
    print('Reading')
    for l in lines:
        print(l)
    if a.check:
        return
    name = src.name[:-len('.canvas.md')] if src.name.endswith('.canvas.md') else src.stem
    out = Path(a.out) if a.out else src.with_name(name + '.html')
    page = tpl.read_text(encoding='utf-8').replace('/*DATA*/null', json.dumps(d, ensure_ascii=False).replace('</', '<\\/'))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print(f'\nPage written to {out}. Open it in a browser; the button prints it or saves it as a PDF (A2 landscape; choose "fit to page" for A3).')


if __name__ == '__main__':
    main()
