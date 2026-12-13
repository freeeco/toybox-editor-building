#!/usr/bin/env python3
"""Checks a patch against the rules in toybox-building.md.

  python3 check_mode.py <file.mode> [more files]                  Mega Tune Modes
  python3 check_mode.py --plugin thump-one <file.preset> [...]      Thump One presets
  python3 check_mode.py --plugin buzz-zone <file.preset> [...]      Buzz Zone presets

Prints every problem it finds and exits with 1 if there are any. It checks the
file's structure and wiring, not how it sounds.
"""
import json, os, re, sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ALL_PORTS = json.load(open(os.path.join(HERE, 'ports.json')))
PORTS = ALL_PORTS['mega-tune']
GUI_NODES = ('Editor Container', 'Effect Controls', 'Tweak Controls')
BASE_TAPS = ['Audio_849298857436', 'Audio_849298857437', 'Audio_849298857439', 'Audio_849298857440',
             'Audio_849298857441', 'Audio_849298857443', 'Audio_849298857444', 'Audio_849298857447',
             'Audio_849298857448', 'Audio_849298857464', 'Audio_849298857482']
SLOT_PARAMS = {f'macro_{k}_{60 + i}' for k in ('knob', 'select', 'button') for i in range(5)} | {
    'macro_blend', 'macro_formant', 'macro_shift'}
NOTES = {'PropertyControl', 'Comment', 'Arrow'}


def is_net(v):
    return v.startswith('Audio_') and ':' not in v and ' ' not in v


def check(path):
    errs = []
    raw = open(path, 'rb').read()
    try:
        raw.decode('ascii')
    except UnicodeDecodeError:
        errs.append('the file has characters outside plain ASCII')
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        return [f'not valid XML: {e}'], []
    if root.tag != 'template' or root.get('selective-load') != '1':
        errs.append('the root element must be <template selective-load="1">')
    if len(root.findall('PARAM')) != 15:
        errs.append(f'expected the 15 PARAM lines from the base graph, found {len(root.findall("PARAM"))}')
    nodes = {g.get('nodeID'): g for g in root.iter('guiNode')}
    for n in GUI_NODES:
        if n not in nodes:
            errs.append(f'missing guiNode "{n}"')
    if 'Editor Container' not in nodes:
        return errs, []

    ec = nodes['Editor Container'].find('nodeXML/View')
    if ec is None or ec.get('id') != 'Editor Container':
        return errs + ['the Editor Container guiNode must hold <View id="Editor Container" ...>'], []

    drivers, readers, counts, targets, value_reads, warns = {}, {}, {}, {}, set(), []
    passthrough = set()
    menus = {}
    for e in ec.iter():
        t = e.tag
        if e is ec or t in ('View', 'Arrow', 'Comment'):
            continue
        if t in ('InputPort', 'OutputPort'):
            # ports of a nested View pass a net through its edge: they count as both ends
            if e.get('value'):
                passthrough.add(e.get('value'))
            continue
        if t == 'PropertyControl':
            tv = e.get('target-value', '')
            if not re.fullmatch(r'[A-Za-z0-9_]+:target_value_\d{5,}', tv):
                errs.append(f'PropertyControl "{e.get("id")}" has a bad target-value "{tv}"')
            elif tv in targets:
                errs.append(f'target-value {tv} is used by two PropertyControls')
            targets[tv] = e.get('parameter')
            if e.get('control-type') == 'menu':
                menus[e.get('parameter')] = e.get('definitions', '')
            continue
        if t in NOTES:
            continue
        if t not in PORTS:
            errs.append(f'unknown module type <{t}>')
            continue
        counts[t] = counts.get(t, 0) + 1
        table = PORTS[t]['ports']
        for k, v in e.attrib.items():
            if k in ('node-data', 'display-colour', 'id', 'meter-type', 'display-mode'):
                continue
            p = table.get(k)
            if p is None:
                errs.append(f'<{t}> has no port "{k}"')
                continue
            choices = [c.lower() for c in (p.get('choices') or '').split('|') if c]
            numeric = re.fullmatch(r'-?\d+(\.\d+)?', v) is not None
            if re.fullmatch(r'-?[\d.]+[eE][-+]?\d+', v):
                errs.append(f'{t}.{k} = "{v}": write numbers as plain decimals, never exponent form')
            elif ':' in v:
                if p['role'] == 'out':
                    errs.append(f'{t}.{k} is an output but holds the value name "{v}"')
                else:
                    value_reads.add(v)
            elif numeric or v.lower() in choices:
                if p['role'] == 'out':
                    errs.append(f'{t}.{k} is an output but holds "{v}" (outputs take a net name)')
            else:
                # a net: Audio_<stem>_<stamp> draws as a cable, any other name as a named connection
                if p['role'] == 'out':
                    if v in drivers:
                        errs.append(f'net {v} is driven twice ({drivers[v]} and {t}.{k})')
                    drivers[v] = f'{t}.{k}'
                else:
                    readers.setdefault(v, []).append(f'{t}.{k}')

    for v in passthrough:
        readers.setdefault(v, ['a View port']); drivers.setdefault(v, 'a View port')
    for v, who in readers.items():
        if v not in drivers:
            errs.append(f'net {v} is read by {who[0]} but nothing drives it')
    for v, who in drivers.items():
        if v not in readers:
            errs.append(f'net {v} from {who} is read by nothing (leave the attribute out)')
    for v in value_reads:
        if v not in targets and not v.startswith(('playhead:', 'system:')):
            errs.append(f'value name {v} has no PropertyControl')
    for tv, param in targets.items():
        if tv not in value_reads:
            warns.append(f'PropertyControl value {tv} ({param}) is read by nothing')
    for t, n in counts.items():
        if n > PORTS[t]['count']:
            errs.append(f'{n} x {t}, the limit is {PORTS[t]["count"]}')
    if counts.get('mono_out', 0) == 0:
        errs.append('no mono_out: the Mode makes no sound')
    for tap in BASE_TAPS:
        if tap not in drivers:
            warns.append(f'base graph net {tap} is missing: fine only if the Mode replaces that part of the base graph on purpose')

    # Panels: every slot bound once, and the patch and panels agree
    panel_params = []
    for n in ('Effect Controls', 'Tweak Controls'):
        if n in nodes:
            for e in nodes[n].iter():
                if e.tag in ('Slider', 'PropertyControl') and e.get('parameter'):
                    panel_params.append(e.get('parameter'))
                    if e.get('control-type') == 'carousel':
                        want = menus.get(e.get('parameter'))
                        if want is None:
                            errs.append(f'the panel menu for {e.get("parameter")} has no menu PropertyControl in the patch')
                        elif want.replace(' ', '') != e.get('definitions', '').replace(' ', ''):
                            errs.append(f'the menu items for {e.get("parameter")} differ between the patch and the panel')
    patch_params = {p for p in targets.values() if p in SLOT_PARAMS}
    for p in patch_params - set(panel_params):
        errs.append(f'{p} is used in the patch but has no control on the panels')
    for p in set(panel_params) - patch_params:
        errs.append(f'the panels show {p} but the patch never reads it')
    if len(panel_params) != 5:
        warns.append(f'expected 5 controls on the panels (Effect 1-2, Tweak 1-3), found {len(panel_params)}')
    return errs, warns


def check_nodes(nodes, ports, errs, warns, self_contained=True):
    drivers, readers, counts, targets, value_reads, passthrough = {}, {}, {}, {}, set(), set()
    for e in nodes:
        t = e.tag
        if t in ('View', 'Arrow', 'Comment', '_multiCopy', 'MidiTrigger', 'Rectangle', 'ListBox'):
            continue
        if t in ('InputPort', 'OutputPort'):
            if e.get('value'):
                passthrough.add(e.get('value'))
            continue
        if t == 'PropertyControl':
            tv = e.get('target-value', '')
            if not re.fullmatch(r'[A-Za-z0-9_]+:target_value_\d{5,}', tv):
                errs.append(f'PropertyControl "{e.get("id")}" has a bad target-value "{tv}"')
            elif tv in targets:
                errs.append(f'target-value {tv} is used by two PropertyControls')
            targets[tv] = e.get('parameter')
            continue
        if t not in ports:
            errs.append(f'unknown module type <{t}> for this plugin')
            continue
        counts[t] = counts.get(t, 0) + 1
        table = ports[t]['ports']
        for k, v in e.attrib.items():
            if k in ('node-data', 'display-colour', 'id', 'meter-type', 'display-mode'):
                continue
            p = table.get(k)
            if p is None:
                errs.append(f'<{t}> has no port "{k}"')
                continue
            choices = [c.lower() for c in (p.get('choices') or '').split('|') if c]
            numeric = re.fullmatch(r'-?\d+(\.\d+)?', v) is not None
            if re.fullmatch(r'-?[\d.]+[eE][-+]?\d+', v):
                errs.append(f'{t}.{k} = "{v}": write numbers as plain decimals, never exponent form')
            elif ':' in v:
                if p['role'] == 'out':
                    errs.append(f'{t}.{k} is an output but holds the value name "{v}"')
                else:
                    value_reads.add(v)
            elif numeric or v.lower() in choices:
                if p['role'] == 'out':
                    errs.append(f'{t}.{k} is an output but holds "{v}" (outputs take a net name)')
            else:
                # a net: Audio_<stem>_<stamp> draws as a cable, any other name as a named connection
                if p['role'] == 'out':
                    if v in drivers:
                        errs.append(f'net {v} is driven twice ({drivers[v]} and {t}.{k})')
                    drivers[v] = f'{t}.{k}'
                else:
                    readers.setdefault(v, []).append(f'{t}.{k}')
    for v in passthrough:
        readers.setdefault(v, ['a View port']); drivers.setdefault(v, 'a View port')
    for v, who in readers.items():
        if v not in drivers:
            (errs if self_contained else warns).append(f'net {v} is read by {who[0]} but nothing in the patch drives it')
    for v, who in drivers.items():
        if v not in readers:
            errs.append(f'net {v} from {who} is read by nothing (leave the attribute out)')
    for v in value_reads:
        if v not in targets and not v.startswith(('playhead:', 'system:')):
            errs.append(f'value name {v} has no PropertyControl')
    for tv, param in targets.items():
        if tv not in value_reads:
            warns.append(f'PropertyControl value {tv} ({param}) is read by nothing')
    for t, n in counts.items():
        if n > ports[t]['count']:
            errs.append(f'{n} x {t}, the limit is {ports[t]["count"]}')
    return counts


def check_snippet(path, plugin):
    errs, warns = [], []
    raw = open(path, 'rb').read()
    # presets carry attribute names such as system:edit_container_only, which the plugin reads
    # fine but a strict XML parser rejects as an unknown namespace prefix
    raw = re.sub(rb'(\s[A-Za-z_][\w.-]*):([\w.-]+=)', rb'\1__\2', raw)
    try:
        raw.decode('ascii')
    except UnicodeDecodeError:
        errs.append('the file has characters outside plain ASCII')
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        return [f'not valid XML: {e}'], []
    if root.tag == 'Parameters':
        if not root.findall('PARAM'):
            errs.append('the preset has no PARAM lines: start from the plugin template in templates/')
        strips = [g for g in root.iter('guiNode') if g.get('nodeID') == 'Utility Strip']
        if len(strips) != 1:
            return errs + ['the preset needs one <guiNode nodeID="Utility Strip"> holding the patch'], warns
        view = strips[0].find('nodeXML/View')
        if view is None or view.get('id') != 'Utility Strip':
            return errs + ['the Utility Strip guiNode must hold <View id="Utility Strip" ...>'], warns
        nodes = [e for e in view.iter() if e is not view]
    elif root.tag == '_multiCopy':
        nodes = list(root.iter())
    else:
        return errs + ['expected a preset (<Parameters> ... </Parameters>) built from the template'], warns
    ports = ALL_PORTS[plugin]
    counts = check_nodes(nodes, ports, errs, warns)
    if not any(t.endswith('_out') for t in counts):
        warns.append('no Output module: the patch makes no sound of its own')
    if plugin == 'thump-one' and counts.get('mono_synth') and counts.get('mono_out'):
        synth = next(e for e in nodes if e.tag == 'mono_synth')
        if not (synth.get('pitch') and synth.get('gate')):
            errs.append('Thump One engine (mono_synth) needs Pitch and Gate wired: once a patch reaches an Output, unwired engine inputs read 0')
    return errs, warns


def main():
    bad = 0
    args = sys.argv[1:]
    plugin = 'mega-tune'
    if args[:1] == ['--plugin']:
        plugin, args = args[1], args[2:]
    for path in args:
        errs, warns = check(path) if plugin == 'mega-tune' else check_snippet(path, plugin)
        print(f'{path}: ' + ('OK' if not errs else f'{len(errs)} problem(s)') + (f', {len(warns)} note(s)' if warns else ''))
        for e in errs:
            print('  - ' + e)
        for w in warns:
            print('  note: ' + w)
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
