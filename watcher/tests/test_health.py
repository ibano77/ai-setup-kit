#!/usr/bin/env python3
"""Break tests for watcher/health.sh · kit v3 (28 Dec 2026)

Run on Linux, as root:   python3 -I watcher/tests/test_health.py [shell]     (default shell: bash; give a zsh path if you have one)
The macOS tools are stand-ins, so this tests the script's logic, not macOS. No network. Works in a temporary folder and removes it.
verdicts() below applies the written rules of skills/check/SKILL.md to each report. Every case names the verdict it must give.
Prints PASS or FAIL per case; exit 1 on any FAIL."""
import datetime, json, os, pathlib, re, shutil, subprocess, sys, tempfile, time

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / 'health.sh'
SHELL = shutil.which(sys.argv[1] if len(sys.argv) > 1 else 'bash')
T = pathlib.Path(tempfile.mkdtemp(prefix='kit_health_')); T.chmod(0o755)
W = T / 'w'; HOME = W / 'home'; ROOT = HOME / '00 - ROOT'; P = ROOT / 'POSTOFFICE'
B = W / 'bin'; H = P / '_HEALTH/health.json'; LOG = P / '000_ACTIVITY_LOG.txt'
FAST = T / 'health_fast.sh'          # same script, every time limit cut to 1 s, for the cases where a tool hangs
FAST.write_text(re.sub(r'\blim (10|30|60) ', 'lim 1 ', SCRIPT.read_text())); FAST.chmod(0o755)
COPY = T / 'health.sh'; shutil.copy(SCRIPT, COPY); COPY.chmod(0o755)
REAL = 'id dirname date sed awk grep head find tr tail cut cat mv mkdir curl bash sh sleep ls cksum pkill'.split()
D = lambda n: (datetime.date.today() - datetime.timedelta(n)).isoformat()
NAME = "Mario's MacBook Pro"         # what the app shows; the network name is Marios-MacBook-Pro


def tool(name, body, folder=None):
    f = (folder or B) / name
    if f.is_symlink() or f.exists(): f.unlink()
    f.write_text('#!/bin/bash\n' + body + '\n'); f.chmod(0o755)

# info = what 'tmutil destinationinfo' prints; a Mount Point line means the disk is connected
def tm(body, info='echo "Name          : B"; echo "Kind          : Local"; echo "Mount Point   : /Volumes/B"; echo "ID            : 1"'):
    tool('tmutil', f'case "$1" in destinationinfo) {info};; *) {body};; esac')

def rm(name): (B / name).unlink()

def df(size, avail, cap, other=None):
    line = lambda s, a, c: f'echo "/dev/x {s * 1048576} 1 {a * 1048576} {c}% /"'
    tool('df', 'echo "Filesystem 1024-blocks Used Available Capacity Mounted on"\nfor l; do :; done\n'
         f'if [ "$l" = / ]; then {line(size, avail, cap)}; else {other or line(size, avail, cap)}; fi')

def fresh():
    subprocess.run(['chmod', '-R', 'u+rwx', str(W)], stderr=subprocess.DEVNULL); shutil.rmtree(W, ignore_errors=True)
    for d in (B, P / '_HEALTH', P / 'CH/IN'): d.mkdir(parents=True)
    for c in REAL: (B / c).symlink_to(shutil.which(c))
    tool('sw_vers', 'echo 26.1'); tool('scutil', 'echo Marios-MacBook-Pro'); tool('hostname', 'echo other-name')
    sysctl(36000); vm(400000, 200000); df(460, 276, 5)
    tool('pmset', "echo \"Now drawing from 'AC Power'\"; echo ' -InternalBattery-0 (id=1)\t80%; charged; 0:00 remaining present: true'")
    tm(f'echo /Volumes/B/{D(1)}-010000.backup')
    tool('pgrep', 'case "$*" in *Claude*) exit 0;; *) exit 1;; esac')
    # stat -f %f: names holding EVICTED carry the dataless flag
    tool('stat', 'shift 2; r=0; for f in "$@"; do if [ -e "$f" ] || [ -L "$f" ]; then case "${f##*/}" in *EVICTED*) echo 1073741824;; *) echo 0;; esac; else r=1; fi; done; exit $r')
    LOG.write_text(f'{D(0)} 09:00 line\n'); (P / '000_README.md').write_text('x')

def sysctl(up, mem=17179869184):
    tool('sysctl', f'''case "$2" in kern.boottime) echo "{{ sec = $(( $(date +%s) - {up} )), usec = 5 }} Thu Dec 24 04:00:00 2026";; hw.pagesize) echo 16384;; hw.memsize) echo {mem};;
vm.swapusage) echo "total = 1024.00M  used = 100.00M  free = 924.00M  (encrypted)";; *) exit 1;; esac''')

def vm(free, inactive): tool('vm_stat', f'echo "Mach Virtual Memory Statistics: (page size of 16384 bytes)"; echo "Pages free:       {free}."; echo "Pages inactive:       {inactive}."')

def run(script=COPY, env=None, args=(), full=False, usual=False):
    e = {'HOME': str(HOME), 'PATH': str(B), 'KIT_POSTOFFICE': str(P), **(env or {})}
    c = [SHELL, str(script), *args]
    if full:     # an 8 KB disk, filled, with an older report on it
        sc = (f'mount -t tmpfs -o size=8k tmpfs "{H.parent}" || exit 99; echo \'{{"written_at":"{D(1)}T00:00:00Z","marker":"OLD"}}\' > "{H}"; head -c 8192 /dev/zero > "{H.parent}/f" 2>/dev/null; '
              + 'env -i ' + ' '.join(f'"{k}={v}"' for k, v in e.items()) + f' {c[0]} {c[1]}; r=$?; cp "{H}" "{T}/kept"; exit $r')
        r = subprocess.run(['unshare', '-m', 'bash', '-c', sc], capture_output=True, text=True)
        assert r.returncode != 99, r.stderr
        shutil.copy(T / 'kept', H); return r
    drop = ['setpriv', '--reuid', '65534', '--regid', '65534', '--clear-groups']
    if usual:    # a broken tailscale in /usr/local/bin, visible only to this run
        inner = f'mount -t tmpfs tmpfs /usr/local/bin && printf \'#!/bin/bash\\nexit 1\\n\' > /usr/local/bin/tailscale && chmod 755 /usr/local/bin/tailscale && exec "$@"'
        c = ['unshare', '-m', 'bash', '-c', inner, 'x', shutil.which('setpriv'), *drop[1:], 'env', '-i', *[f'{k}={v}' for k, v in e.items()], *c]
        return subprocess.run(c, capture_output=True, text=True, cwd='/')
    return subprocess.run([shutil.which('setpriv'), *drop[1:], *c], env=e, capture_output=True, text=True, cwd='/')


# ---------- the reader: one verdict per item, from the written rules only
U = 'UNKNOWN'
ITEMS = 'report uptime disk memory swap power battery icloud vpn time_machine claude_desktop local_llm activity_log'.split()

def mac_id(device):      # the command line quoted in SKILL.md
    return subprocess.run(['bash', '-c', "printf '%s' \"$1\" | LC_ALL=C tr 'A-Z' 'a-z' | LC_ALL=C tr -cd 'a-z0-9' | cksum | cut -d' ' -f1", 'x', device], capture_output=True, text=True).stdout.strip()

def verdicts(device=NAME, macs=1):
    none = {i: U for i in ITEMS}
    try:
        j = json.loads(H.read_text())
        a = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(j['written_at'].replace('Z', '+00:00'))).total_seconds() / 60
    except Exception: return none
    if a > 15: return {**none, 'report': 'WARN'}
    try: good = a >= -5 and j['schema'] == 'kit-health-4' and j['checks_done'] + len(j['could_not_check']) == j['checks_expected']
    except Exception: return none
    if not good or (j.get('mac_id') != mac_id(device) and macs > 1): return none
    cn = {c['check'] for c in j['could_not_check']}; v = {'report': 'PASS'}
    def put(item, bad, null): v[item] = bad or (U if null or item in cn else 'PASS')
    g = j.get
    put('uptime', None, g('uptime_h') is None)
    x = g('disk_used_pct'); put('disk', x is not None and ('FAIL' if x > 90 else 'WARN' if x > 80 else None), x is None)
    x = g('mem_free_gb'); put('memory', x is not None and x < 4 and 'WARN', x is None)
    x = g('swap_used_mb'); put('swap', x is not None and x > 1024 and 'WARN', x is None)
    x = g('power'); put('power', x and x not in ('AC Power', 'Battery Power') and 'WARN', x is None)      # laptop rule
    x = g('battery'); put('battery', x and x != 'none' and int(x[:-1]) < 20 and 'WARN', x is None)
    x = g('icloud_pending_to_open'); put('icloud', x and 'WARN', x is None or g('icloud_pending_files') is None or 'icloud' in cn)
    x = g('tailscale'); v['vpn'] = 'PASS' if x == 'Running' and 'vpn' not in cn else 'skip' if x == 'not-found' else 'WARN' if x and x != 'Running' else U
    x, d = g('time_machine_last'), g('time_machine_age_days'); put('time_machine', (x == 'none' or (d is not None and d > 7)) and 'WARN', x is None)
    x = g('claude_desktop'); put('claude_desktop', x == 'not-running' and 'WARN', x is None)
    x = j['local_llm']
    v['local_llm'] = ((U if 'local_llm' in cn else 'skip') if not x['configured'] else 'WARN' if x['http'] in ('down', 'wrong-answer') or (x['http'] == 'up' and x['process'] == 'not-running')
                      else 'PASS' if x['http'] == 'up' and 'local_llm' not in cn else U)
    x = j['activity_log']; put('activity_log', (x['state'] in ('missing', 'empty') or (x['age_days'] or 0) > 14) and 'WARN', x['state'] in ('no-date', 'unreadable'))
    return v


# ---------- setups
def old_report(): H.write_text(json.dumps({"written_at": D(1) + "T00:00:00Z", "schema": "kit-health-4", "checks_expected": 12, "checks_done": 12, "could_not_check": []}))
def placeholder(d):
    def f(): (P / d).mkdir(parents=True, exist_ok=True); (P / d / '.a.txt.icloud').touch()
    return f
def placeholder_log(): (P / 'CH/.000_ACTIVITY_LOG.txt.icloud').touch()
def evicted_log():
    (P / 'CH/000_ACTIVITY_LOG.txt').touch(); tool('stat', 'shift 2; for f in "$@"; do case "$f" in */CH/000_ACTIVITY_LOG.txt) echo 1073741824;; *) echo 0;; esac; done')
def project_log(where='Garden', old=False):
    d = ROOT / where; d.mkdir(parents=True)
    if old: (d / '.000_ACTIVITY_LOG.txt.icloud').touch(); return
    (d / '000_ACTIVITY_LOG.txt').touch(); tool('stat', f'shift 2; for f in "$@"; do case "$f" in *"{where}/000_ACTIVITY_LOG.txt") echo 1073741824;; *) echo 0;; esac; done')
def archive(): (P / 'CH/DONE').mkdir(); (P / 'CH/DONE/EVICTED old.md').touch(); (ROOT / 'EVICTED paper.pdf').touch(); (P / 'CH/DONE/.b.txt.icloud').touch()
def locked(path): return lambda: dict(pre=lambda: path.chmod(0))
def hidden(): placeholder('CH/IN')(); return dict(pre=lambda: (P / 'CH').chmod(0))
def no_write(): old_report(); return dict(pre=lambda: H.parent.chmod(0o555))
def planted(in_tmp):       # a link that leads the writer to a file or folder outside the projects folder
    def f():
        (W / 'far').mkdir(); (W / 'far/health.json.tmp').write_text('MINE')
        if in_tmp: (H.parent / 'health.json.tmp').symlink_to(W / 'far/health.json.tmp')
        else: H.parent.rmdir(); H.parent.symlink_to(W / 'far')
    return f
def conf(t): d = HOME / '.claude-kit/mlx'; d.mkdir(parents=True, exist_ok=True); (d / 'server.conf').write_text(t)
def hang(name, body='exec sleep 30'): return lambda: (tool(name, body), dict(script=FAST))[1]
def link(target_inside, evicted=False):
    def f():
        t = (P / 'CH/real') if target_inside else (W / 'far'); t.mkdir(); (P / 'CH/L').symlink_to(t)
        if evicted: (t / 'EVICTED').touch()
    return f
def shut_link(): (W / 'far/in').mkdir(parents=True); (P / 'CH/L').symlink_to(W / 'far/in'); return dict(pre=lambda: (W / 'far/in').chmod(0))
def post_is_link(): (W / 'far').mkdir(); shutil.move(str(P), str(W / 'far/PO')); P.symlink_to(W / 'far/PO'); (P / 'CH/IN/EVICTED').touch()
def ts(state, on, peer='true'): return lambda: tool('tailscale', f'''printf '%s\\n' '{{' '  "BackendState": "{state}",' '  "Self": {{' '    {on}' '  }},' '  "Peer": {{' '      "Online": {peer}' '  }}' '}}' ''')
UP = 'case "$*" in *v1/models*) echo \'{"object": "list", "data": []}\';; esac'
def llm(port="export MLX_PORT='8080'  # local\n", curl=UP): return lambda: (tool('pgrep', 'exit 0'), tool('curl', curl), conf(port))[-1]
def port(curl=None, no_curl=False):
    def f():
        if curl: tool('curl', curl)
        if no_curl: rm('curl')
        return dict(env={'KIT_MLX_PORT': '59999'})
    return f
def ups(): tool('pmset', "echo \"Now drawing from 'Battery Power'\"; echo ' -Back-UPS (id=2)\t100%; charging'; echo ' -InternalBattery-0 (id=1)\t5%; discharging'")
def vanishing(): c = HOME / 'once'; tool('stat', f'if [ ! -e "{c}" ]; then : > "{c}"; exit 1; fi; shift 2; for f in "$@"; do echo 0; done')
def many():
    for i in range(40):
        d = P / f'CH/IN/a b {i}/ü "q" \' $x'; d.mkdir(parents=True)
        for k in range(10): (d / f'n\n{k}.md').touch()
def old_schema(): return dict(after=lambda: H.write_text(H.read_text().replace('kit-health-4', 'kit-health-3')))
OK = lambda: None

# name, item, the verdict it must give, setup
BROKEN = [
 ('main folder missing', 'report', U, lambda: shutil.move(str(P), str(W / 'gone')) and None),
 ('activity log missing', 'activity_log', 'WARN', lambda: LOG.unlink()),
 ('activity log empty', 'activity_log', 'WARN', lambda: LOG.write_text('') and None),
 ('activity log: last line from 2025', 'activity_log', 'WARN', lambda: LOG.write_text('2025-01-01 09:00 line\n') and None),
 ('activity log: only a date in the future', 'activity_log', U, lambda: LOG.write_text(f'{D(-30)} 09:00 line\n') and None),
 ('activity log: no date', 'activity_log', U, lambda: LOG.write_text('"quoted" log line\n') and None),
 ('activity log not readable', 'activity_log', U, locked(LOG)), ('activity log cannot be read, awk hides it', 'activity_log', U, lambda: tool('cat', 'exit 1')),
 ('vm_stat missing', 'memory', U, lambda: rm('vm_stat')), ('sysctl missing', 'memory', U, lambda: rm('sysctl')),
 ('df missing', 'disk', U, lambda: rm('df')), ('disk 96 % full, small system volume shows 5 %', 'disk', 'FAIL', lambda: df(460, 20, 5)),
 ('projects disk full, main disk fine', 'disk', 'FAIL', lambda: df(460, 276, 5, 'echo "/dev/y 100000000 1 0 100% /Volumes/Y"')),
 ('main disk full, projects disk gives no answer', 'disk', 'FAIL', lambda: df(460, 20, 5, 'exit 1')),
 ('main disk fine, projects disk gives no answer', 'disk', U, lambda: df(460, 276, 5, 'exit 1')),
 ('tmutil missing', 'time_machine', U, lambda: rm('tmutil')), ('tmutil fails', 'time_machine', U, lambda: tm('echo "Failed to find machine directory" >&2; exit 1')),
 ('last backup 30 days old', 'time_machine', 'WARN', lambda: tm(f'echo /Volumes/B/{D(30)}-010000.backup')),
 ('backup disk not connected: macOS is not asked to connect it', 'time_machine', U, lambda: tm(f'echo /Volumes/B/{D(30)}-010000.backup', 'echo "Name          : B"; echo "Kind          : Network"; echo "ID            : 1"')),
 ('no backup disk set up', 'time_machine', U, lambda: tm(f'echo /Volumes/B/{D(30)}-010000.backup', 'echo "tmutil: No destinations configured."')),
 ('tmutil cannot list the backup disks', 'time_machine', U, lambda: tm(f'echo /Volumes/B/{D(0)}-010000.backup', 'exit 1')),
 ('tmutil says it failed but ends with 0 (seen on macOS 27.2.1)', 'time_machine', U, lambda: tm('echo "Failed to mount backup destination, error: Code=18"')),
 ('pgrep missing', 'claude_desktop', U, lambda: rm('pgrep')),
 ('Claude runs only for another user', 'claude_desktop', 'WARN', lambda: tool('pgrep', 'case "$*" in *-u*) exit 1;; *Claude*) exit 0;; *) exit 1;; esac')),
 ('pmset missing', 'power', U, lambda: rm('pmset')), ('UPS listed before a 5 % battery', 'battery', 'WARN', ups),
 ('disk full while writing', 'report', 'WARN', lambda: dict(full=True)), ('job never runs', 'report', 'WARN', lambda: (old_report(), dict(norun=True))[1]),
 ('cannot write the report', 'report', 'WARN', no_write), ('health.json is a folder', 'report', U, lambda: H.mkdir()),
 ('report from another Mac, two Macs in use', 'report', U, lambda: (tool('scutil', 'echo Other-Mac'), dict(macs=2))[1]),
 ('report in the old format', 'report', U, old_schema),
 ('placeholder file (macOS 13 and older)', 'icloud', 'WARN', placeholder('CH/IN')), ('placeholder in a deep folder', 'icloud', 'WARN', placeholder('CH/IN/a/b/c/d')),
 ('file only in iCloud (macOS 14 and later)', 'icloud', 'WARN', lambda: (P / 'CH/IN/EVICTED.txt').touch()),
 ('activity log only in iCloud', 'icloud', 'WARN', placeholder_log), ('activity log of a channel only in iCloud', 'icloud', 'WARN', lambda: evicted_log()),
 ('activity log of a project only in iCloud', 'icloud', 'WARN', project_log), ('the same, placeholder (macOS 13)', 'icloud', 'WARN', lambda: project_log('My garden/2026', True)),
 ('folder that cannot be read', 'icloud', U, hidden), ('stat missing', 'icloud', U, lambda: rm('stat')),
 ('stat answers in words', 'icloud', U, lambda: tool('stat', 'echo dataless')),
 ('linked folder outside the projects folder', 'icloud', U, link(False, True)), ('linked folder outside, locked', 'icloud', U, shut_link),
 ('POSTOFFICE itself is a link', 'icloud', 'WARN', post_is_link),
 ('VPN tool broken', 'vpn', 'WARN', lambda: tool('tailscale', 'exit 1')), ('VPN tool broken, not on the job\'s PATH', 'vpn', 'WARN', lambda: dict(usual=True)),
 ('VPN up, this Mac offline', 'vpn', 'WARN', ts('Running', '"Online": false')), ('VPN up, says nothing on this Mac', 'vpn', U, ts('Running', '"X": 1', 'true')),
 ('VPN stopped', 'vpn', 'WARN', ts('Stopped', '"Online": false')),
 ('model server not answering', 'local_llm', 'WARN', port()), ('same, port in quotes', 'local_llm', 'WARN', lambda: conf('MLX_PORT="59999"\n')),
 ('curl missing, server set up', 'local_llm', U, port(no_curl=True)), ('another program answers on the port', 'local_llm', 'WARN', port('echo hello')),
 ('server answers, but mlx is not running', 'local_llm', 'WARN', port(UP)), ('settings file without a port', 'local_llm', U, lambda: conf('# empty\n')),
 ('settings folder locked', 'local_llm', U, lambda: (conf('MLX_PORT=8080\n'), dict(pre=lambda: (HOME / '.claude-kit').chmod(0)))[1]),
 ('tmutil hangs', 'time_machine', U, hang('tmutil')), ('df hangs', 'disk', U, hang('df')), ('tailscale hangs', 'vpn', 'WARN', hang('tailscale')),
 ('pmset hangs', 'power', U, hang('pmset')), ('stat hangs (search takes too long)', 'icloud', U, hang('stat')),
]
HEALTHY = [      # setup must raise nothing, except what is named
 ('laptop on charger', {}, OK), ('desktop without a battery', {}, lambda: tool('pmset', "echo \"Now drawing from 'AC Power'\"")),
 ('laptop on battery, 60 %', {}, lambda: tool('pmset', "echo \"Now drawing from 'Battery Power'\"; echo ' -InternalBattery-0 (id=1)\t60%; discharging'")),
 ('VPN running, a peer offline', {}, ts('Running', '"Online": true', 'false')), ('model server up, port in quotes', {}, llm()), ('port written 08080', {}, llm('MLX_PORT=08080\n')),
 ('model server busy for more than 2 s', {'local_llm': U}, llm(curl='exit 28')),
 ('backups not readable (usual)', {'time_machine': U}, lambda: tm('echo "tmutil: latestbackup requires Full Disk Access privileges." >&2; exit 80')),
 ('backup dated tomorrow (flew west)', {}, lambda: tm(f'echo /Volumes/B/{D(-1)}-010000.backup')),
 ('nothing logged for 10 days', {}, lambda: LOG.write_text(f'{D(10)} 09:00 line\n') and None),
 ('log newest first, notes, accents, no final newline', {}, lambda: LOG.write_bytes(f'- {D(0)} 10:00 · perché "x" \\ y\n  note\n{D(200)} 09:00 a\nFine'.encode()) and None),
 ('400 files, odd names, deep folders', {}, many), ('a file vanishes during the search', {}, vanishing), ('link to a folder inside the projects folder', {}, link(True)),
 ('other files only in iCloud: counted, no alarm', {}, archive),
 ('old activity logs in 00 ARCHIVE only in iCloud: no alarm', {}, lambda: project_log('Garden/00 ARCHIVE')), ('and as a placeholder: no alarm', {}, lambda: project_log('Garden/00 ARCHIVE', True)), ('the same in _to_delete: no alarm', {}, lambda: project_log('Garden/_to_delete')),
 ('just started', {}, lambda: sysctl(60)), ('second run over an earlier report', {}, old_report),
 ('one Mac, name in the app differs', {}, lambda: tool('scutil', 'echo Renamed')),
 ('Mac with 8 GB, normal use (known: always warns)', {'memory': 'WARN'}, lambda: (sysctl(36000, 8589934592), vm(5000, 110000))[-1]),
]

# the reason must be the true one, not only the verdict
WHY = {'tmutil hangs': 'tmutil gave no list of backup disks', 'tmutil cannot list the backup disks': 'tmutil gave no list of backup disks',
       'no backup disk set up': 'no backup disk is connected, or none is set up'}

def case(setup):
    fresh(); k = setup() or {}
    if not isinstance(k, dict): k = {}
    pre, after, norun, macs = k.pop('pre', None), k.pop('after', None), k.pop('norun', 0), k.pop('macs', 1)
    subprocess.run(['chown', '-hR', '65534:65534', str(W)])
    if pre: pre()
    t = time.time(); r = None if norun else run(**k); t = time.time() - t
    subprocess.run(['chmod', '-R', 'u+rwx', str(W)], stderr=subprocess.DEVNULL)
    if after: after()
    return r, verdicts(macs=macs), t

def main():
    bad = n = 0
    def say(ok, text):
        nonlocal bad, n
        n += 1; bad += not ok; print(('PASS  ' if ok else 'FAIL  ') + text, flush=True)
    print(f'health.sh tests · shell: {SHELL} · {datetime.date.today()}\n\n== Broken: the check must show it')
    for name, item, want, setup in BROKEN:
        r, v, t = case(setup)
        others = [f'{i}={x}' for i, x in v.items() if i != item and x not in ('PASS', 'skip')] if item != 'report' else []
        why = '; '.join(c['why'] for c in json.loads(H.read_text()).get('could_not_check', [])) if v['report'] == 'PASS' else ''
        say(v[item] == want and WHY.get(name, why) == why, f'{name}: {item} = {v[item]}' + (f' (wanted {want})' if v[item] != want else '') + (f' · {why}' if why else '') + (f' · also {" ".join(others)}' if others else '')
            + (f' · exit {r.returncode}' if r and r.returncode else '') + (f' · {t:.0f} s with limits cut to 1 s' if t > 1 else ''))
    print('\n== Healthy: no false alarm')
    for name, allowed, setup in HEALTHY:
        r, v, t = case(setup); got = {i: x for i, x in v.items() if x not in ('PASS', 'skip')}
        say(got == allowed and r.returncode == 0 and not r.stderr, f'{name}: ' + (' '.join(f'{i}={x}' for i, x in got.items()) or 'no alarm') + (f' · stderr {r.stderr!r}' if r.stderr else ''))
    print('\n== What it writes')
    fresh(); subprocess.run(['chown', '-hR', '65534:65534', str(W)])
    before = sorted(map(str, W.rglob('*'))); r = run(args=['--print']); j = json.loads(r.stdout)
    say(sorted(map(str, W.rglob('*'))) == before and j['schema'] == 'kit-health-4', '--print shows a valid report and writes nothing')
    r = run(); new = sorted(set(map(str, W.rglob('*'))) - set(before))
    say(new == [str(H)], 'a normal run adds one file: _HEALTH/health.json')
    txt = H.read_text().lower(); say(not any(w in txt for w in ('mario', 'macbook', str(HOME).lower(), 'nobody')), 'no user name, computer name or path in the report')
    say(json.loads(H.read_text())['mac_id'] == mac_id(NAME) == mac_id('Mario’s MacBook Pro'), 'the Mac number matches the name shown by the app (straight or curly apostrophe)')
    left = [x for x in subprocess.run(['ps', '-eo', 'user:20,stat,comm'], capture_output=True, text=True).stdout.splitlines() if x.split()[0] in ('nobody', '65534') and x.split()[1][0] != 'Z' and x.split()[2] == 'sleep']
    for in_tmp in (True, False):
        r, v, t = case(planted(in_tmp)); say(r.returncode == 1 and (W / 'far/health.json.tmp').read_text() == 'MINE' and not (W / 'far/health.json').exists(),
            f'a planted link ({"the temporary file" if in_tmp else "the _HEALTH folder"}): exit 1, the file outside is untouched')
    for slash in ('', '/'):
        fresh(); evicted_log(); subprocess.run(['chown', '-hR', '65534:65534', str(W)]); j = json.loads(run(env={'KIT_POSTOFFICE': str(P) + slash}, args=['--print']).stdout)
        say(j['icloud_pending_to_open'] == 1, f'one log of POSTOFFICE only in iCloud is counted once (path given {"with" if slash else "without"} a slash at the end)')
    say(not left, 'no helper process is left running after a normal run')
    print(f'\n{n - bad} of {n} passed')
    return bad

try: code = 1 if main() else 0
finally:
    subprocess.run(['chmod', '-R', 'u+rwx', str(T)], stderr=subprocess.DEVNULL); shutil.rmtree(T, ignore_errors=True)
sys.exit(code)
