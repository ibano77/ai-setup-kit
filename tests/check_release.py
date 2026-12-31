#!/usr/bin/env python3
"""Release check for the AI Setup Kit. kit v3 (28 Dec 2026)

Run from the kit's own folder:   python3 tests/check_release.py
Test the checker itself:         python3 tests/check_release.py --selftest

It only reads the kit. It needs Python 3.8 or later and nothing else, and it
does not use the network. It prints PASS or FAIL lines and ends with code 1 if
anything failed. (--selftest writes a small fake kit in a temporary folder and
removes it.)

A PASS means only that these checks found nothing. It does not say that the
texts are true, or that a translation is good. It does not run the watcher:
for that, python3 -I watcher/tests/test_health.py (on Linux, as root).
"""
import argparse
import hashlib
import json
import plistlib
import re
import shutil
import sys
import tempfile
import zipfile
import zlib
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True

CORE_LIMIT = 3500   # bytes: each core file must be smaller than this
DESC_LIMIT = 1024   # characters: Claude help page on custom skills, read 24 Dec 2026
NAME_LIMIT = 64     # characters: same page

# Pages that must exist in English (.md) and Italian (.it.md).
BILINGUAL = """
README.md QUICKSTART.md
docs/README.md docs/switch-off.md docs/for-your-helper.md
guides/README.md guides/online-copy-and-restore-test.md guides/lean-rulebook.md
guides/review-the-text-as-applied.md guides/several-ais-side-by-side.md
guides/why-did-you-do-that.md
setup-kit/costs/costs.md setup-kit/questionnaire/questionnaire.md
setup-kit/runbook/runbook.md setup-kit/modules/rdp/README.md
setup-kit/rules/CLAUDE_RULES.md setup-kit/rules/CORE_always-on.md
setup-kit/rules/COPY_core.md
setup-kit/rules/edition_claude.md
setup-kit/rules/principle_research-languages_v1a.md
templates/small-firm/README.md templates/small-firm/client-card.md
templates/small-firm/call-to-quote.md templates/small-firm/website-check.md
templates/small-firm/lead-scoring.md templates/small-firm/folders-and-approvals.md
""".split()

# Pages that are in English only, on purpose. A page on neither list is a FAIL.
ENGLISH_ONLY = """
CHANGELOG.md SECURITY.md posts/ skills/ tests/ watcher/ plugins/
templates/BRIDGE_000_README.md templates/POSTOFFICE_000_README.md
setup-kit/costs/README.md setup-kit/questionnaire/README.md
setup-kit/rules/README.md setup-kit/runbook/README.md
""".split()

CORE_EN = "setup-kit/rules/CORE_always-on.md"
CORE_IT = "setup-kit/rules/CORE_always-on.it.md"
# The page people copy from holds the same text in one grey box.
COPY_PAGES = {CORE_EN: "setup-kit/rules/COPY_core.md", CORE_IT: "setup-kit/rules/COPY_core.it.md"}
SAFETY = "plugins/ai-setup-kit-safety"
# Fingerprints of the approved core texts, one line each: "<sha256>  <path>". The maintainer writes this file
# after the owner has approved the wording:  shasum -a 256 setup-kit/rules/CORE_always-on*.md > tests/approved-core.sha256
APPROVED = "tests/approved-core.sha256"
COPIES = [(CORE_EN, SAFETY + "/CORE_always-on.md"),
          ("skills/check", SAFETY + "/skills/check")]
KIT_ZIP = "ready-to-upload/kit-setup.zip"
REPO = "ibano77/ai-setup-kit"

# Files that exist only after the setup, on the user's Mac: not part of the kit.
RUNTIME_NAMES = set("""
000_README.md 000_ACTIVITY_LOG.txt local-rules.md notes.md channels.md
devices.md kit-setup.json health.json health.err health.out
""".split())
RUNTIME_START = ("POSTOFFICE/", "BRIDGE/", "RDP/", "_", "~", "$", "/", "<", "{", "00 ", "TO-")

# The price wording, in the kit's two languages.
PRICE_WORDS = ("price not proven, see the vendor page",
               "prezzo non provato, vedi la pagina del fornitore")
# Dated records: old names and old prices may stand there.
HISTORY = ("CHANGELOG.md", "posts/")

TEXT_ENDS = {".md", ".sh", ".py", ".json", ".plist", ".sha256", ".txt", ".csv", ".html",
             ".yml", ".yaml", ".toml", ".command", ""}
JUNK = {".DS_Store", "__pycache__", "__MACOSX", "kit-lint", ".venv", "_KIT", "_HEALTH"}


class Report:
    def __init__(self):
        self.lines = []
        self.failed = 0
        self.fails = {}

    def add(self, check, problems, good):
        self.fails[check] = list(problems)
        if problems:
            self.failed += len(problems)
            self.lines += ["FAIL  %s: %s" % (check, p) for p in problems]
        else:
            self.lines.append("PASS  %s: %s" % (check, good))


class Kit:
    """One read of the tree. Keeps paths as text with '/' between folders."""

    def __init__(self, root):
        self.root = Path(root).resolve()
        self.files = []
        self.junk = []
        self.links_out = []
        for p in sorted(self.root.rglob("*")):
            rel = p.relative_to(self.root)
            if rel.parts[0] == ".git":
                continue
            bad = [part for part in rel.parts if part in JUNK]
            if bad:
                if rel.name in JUNK:
                    self.junk.append(rel.as_posix())
                continue
            if p.is_symlink():
                self.links_out.append(rel.as_posix())
            elif p.is_file():
                self.files.append(rel.as_posix())
        self.fileset = set(self.files)
        self.names = {PurePosixPath(f).name for f in self.files}
        self.cache = {}
        self.not_utf8 = []

    def text(self, rel):
        if rel not in self.cache:
            raw = (self.root / rel).read_bytes()
            try:
                self.cache[rel] = raw.decode("utf-8")
            except UnicodeDecodeError:
                self.not_utf8.append(rel)
                self.cache[rel] = raw.decode("utf-8", "replace")
        return self.cache[rel]

    def md(self):
        return [f for f in self.files if f.endswith(".md")]

    def exists(self, rel):
        rel = rel.rstrip("/")
        return rel in ("", ".") or rel in self.fileset or any(
            f.startswith(rel + "/") for f in self.files)


def in_list(rel, entries):
    return any(rel == e or (e.endswith("/") and rel.startswith(e)) for e in entries)


def join(folder, target):
    """Join two kit paths. None if the result leaves the kit."""
    parts = [] if folder in ("", ".") else folder.split("/")
    for part in target.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                return None
            parts.pop()
        else:
            parts.append(part)
    return "/".join(parts)


FENCE = re.compile(r"^\s*(?:>\s*)*(```+|~~~+)")


def md_lines(text):
    """(line number, text, inside a code block) for each line."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        mark = FENCE.match(line)
        if mark:
            kind = mark.group(1)[0]
            if fence is None:
                fence = kind
            elif fence == kind:
                fence = None
            yield number, line, True
        else:
            yield number, line, fence is not None


def shape(text):
    found = {"headings": [], "list items": [], "table rows": [], "code blocks": []}
    was_code = False
    for number, line, code in md_lines(text):
        if code:
            if not was_code:
                found["code blocks"].append(number)
            was_code = True
            continue
        was_code = False
        body = re.sub(r"^\s*(?:>\s?)*", "", line)
        head = re.match(r"(#{1,6})\s+\S", body)
        if head:
            found["headings"].append((number, len(head.group(1))))
        elif re.match(r"(?:[-*+]|\d+[a-z]?[.)])\s+\S", body):
            found["list items"].append(number)
        elif body.startswith("|"):
            found["table rows"].append(number)
    return found


def check_twins(kit, rep):
    bad = []
    for en in BILINGUAL:
        it = en[:-3] + ".it.md"
        missing = [f for f in (en, it) if f not in kit.fileset]
        if missing:
            bad += ["%s is missing" % f for f in missing]
            continue
        a, b = shape(kit.text(en)), shape(kit.text(it))
        for kind in a:
            if len(a[kind]) != len(b[kind]):
                bad.append("%s has %d %s, the Italian page has %d"
                           % (en, len(a[kind]), kind, len(b[kind])))
        if len(a["headings"]) == len(b["headings"]):
            for (la, x), (lb, y) in zip(a["headings"], b["headings"]):
                if x != y:
                    bad.append("%s:%d is a level %d heading, Italian line %d is level %d"
                               % (en, la, x, lb, y))
                    break
    for f in kit.md():
        if f.endswith(".it.md"):
            if f[:-6] + ".md" not in kit.fileset:
                bad.append("%s has no English page" % f)
            elif f[:-6] + ".md" not in BILINGUAL:
                bad.append("%s: its English page is not on the bilingual list" % f)
        elif f not in BILINGUAL and not in_list(f, ENGLISH_ONLY):
            bad.append("%s is on neither list (bilingual, English only)" % f)
    rep.add("twins", bad, "%d pages, English and Italian have the same shape" % len(BILINGUAL))


def check_copies(kit, rep):
    bad = []
    for first, second in COPIES:
        def tree(base):
            if base in kit.fileset:
                return {"": (kit.root / base).read_bytes()}
            return {f[len(base):]: (kit.root / f).read_bytes()
                    for f in kit.files if f.startswith(base + "/")}
        a, b = tree(first), tree(second)
        if not a:
            bad.append("%s is missing" % first)
        for name in sorted(set(a) | set(b)):
            if name not in b:
                bad.append("%s%s has no copy in %s" % (first, name, second))
            elif name not in a:
                if a:
                    bad.append("%s%s is not in %s" % (second, name, first))
            elif a[name] != b[name]:
                bad.append("%s%s differs from %s%s" % (second, name, first, name))
    rep.add("plugin copies", bad, "the safety plugin's files equal the full kit's")


def slug(title):
    title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
    title = re.sub(r"[`*]", "", title).strip().lower()
    return re.sub(r"[^\w\- ]", "", title).replace(" ", "-")


def anchors(text):
    seen, out = {}, set()
    for _, line, code in md_lines(text):
        head = None if code else re.match(r"#{1,6}\s+(.*?)\s*#*\s*$", line)
        if head:
            s = slug(head.group(1))
            count = seen.get(s, 0)
            seen[s] = count + 1
            out.add(s if not count else "%s-%d" % (s, count))
    out.update(re.findall(r"<a\s+(?:name|id)=[\"']([^\"']+)", text))
    return out


LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
REFLINK = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s|$)")
URL = re.compile(r"https?://[^\s)>\"'`|]+")
OWN = re.compile(r"https?://(?:github\.com/%s/(?:blob|raw|tree)/[^/\s]+/|"
                 r"raw\.githubusercontent\.com/%s/(?:refs/heads/)?[^/\s]+/)([^\s)>\"'`|#?]+)"
                 % (re.escape(REPO), re.escape(REPO)))
TOPS = (r"docs|guides|setup-kit|skills|templates|tests|watcher|posts|plugins|"
        r"ready-to-upload|\.claude-plugin")
PATH_IN_TEXT = re.compile(r"(?<![\w/.<>{}$~-])((?:\.\./)*(?:%s)/[\w./-]*\w\.\w+)" % TOPS)
TICKED = re.compile(r"`([^`\n]+)`")
FILE_ENDS = (".md", ".sh", ".plist", ".zip", ".py")


def check_links(kit, rep):
    bad, count = [], 0
    for f in kit.md():
        folder = f.rpartition("/")[0]
        text = kit.text(f)
        for number, line, code in md_lines(text):
            where = "%s:%d" % (f, number)
            for own in OWN.findall(line):
                count += 1
                if not kit.exists(own.rstrip(".,;:")):
                    bad.append("%s web address points at %s, which is not in the kit" % (where, own))
            if not code:
                clean = TICKED.sub("", line)
                for target in LINK.findall(clean) + REFLINK.findall(clean):
                    if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                        continue
                    count += 1
                    path, _, anchor = target.partition("#")
                    path = path.replace("%20", " ")
                    real = f if not path else join(folder, path)
                    if real is None or path.startswith("/") or not kit.exists(real):
                        bad.append("%s link to %s: no such file" % (where, target))
                    elif anchor and real.endswith(".md") and anchor not in anchors(kit.text(real)):
                        bad.append("%s link to %s: no such heading" % (where, target))
            if in_list(f, HISTORY):
                continue
            plain = LINK.sub("", URL.sub("", line))
            named = {m.rstrip(".") for m in PATH_IN_TEXT.findall(plain)}
            for tick in TICKED.findall(plain):
                tick = tick.strip()
                if re.search(r"[\s<>{}*…]", tick) or tick.startswith(RUNTIME_START):
                    continue
                if re.match(r"(?:\.\./)*(?:%s)/" % TOPS, tick) or tick.endswith(FILE_ENDS):
                    named.add(tick)
            for name in sorted(named):
                last = PurePosixPath(name).name
                if last in RUNTIME_NAMES or last.startswith("."):
                    continue
                if re.fullmatch(r"[\w-]+\.zip", name) and name != "kit-setup.zip" \
                        and kit.exists("skills/" + name[:-4]):
                    continue    # a filled skill: /kit-setup makes it on the user's Mac
                count += 1
                if "/" not in name:
                    if last not in kit.names:
                        bad.append("%s names %s: no such file in the kit" % (where, name))
                    continue
                near = join(folder, name)
                if not (kit.exists(name) or (near is not None and kit.exists(near))):
                    extra = " (build it before the release)" if name.endswith(KIT_ZIP) else ""
                    bad.append("%s names %s: not in the kit%s" % (where, name, extra))
    rep.add("links", bad, "%d links and named paths exist" % count)


def sha(kit, f):
    return hashlib.sha256((kit.root / f).read_bytes()).hexdigest()


def check_core(kit, rep):
    bad, sizes, approved = [], [], {}
    if APPROVED in kit.fileset:
        approved = {name: number for number, name in
                    re.findall(r"^([0-9a-f]{64})[ *]+(\S+)$", kit.text(APPROVED), re.M)}
    else:
        bad.append("%s is missing: write it once the owner has approved the core texts" % APPROVED)
    for f in (CORE_EN, CORE_IT):
        if f not in kit.fileset:
            bad.append("%s is missing" % f)
            continue
        size = len((kit.root / f).read_bytes())
        sizes.append(str(size))
        if APPROVED in kit.fileset and sha(kit, f) != approved.get(f):
            bad.append("%s is not the approved text (its fingerprint is not in %s)" % (f, APPROVED))
        if size >= CORE_LIMIT:
            bad.append("%s has %d bytes, the limit is under %d" % (f, size, CORE_LIMIT))
        page = COPY_PAGES[f]
        if page in kit.fileset and not kit.text(page).endswith("```text\n" + kit.text(f).rstrip("\n") + "\n```\n"):
            bad.append("the box in %s is not the text of %s" % (page, f))
    rep.add("core text", bad, "the approved texts, %s bytes, both under %d" % (" and ".join(sizes), CORE_LIMIT))


WATCHER = ("health.sh", "health-watcher.plist")


def check_watcher(kit, rep):
    """/kit-setup shows the user these two numbers; the install stops if a file was changed."""
    f, bad = "skills/kit-setup/SKILL.md", []
    text = kit.text(f) if f in kit.fileset else ""
    for name in WATCHER:
        said = re.findall(r"\b([0-9a-f]{64}) +%s(?![\w.-])" % re.escape(name), text)
        if "watcher/" + name not in kit.fileset:
            bad.append("watcher/%s is missing" % name)
        elif said != [sha(kit, "watcher/" + name)]:
            bad.append("%s: the number for %s should be %s, once" % (f, name, sha(kit, "watcher/" + name)))
    rep.add("watcher numbers", bad, "/kit-setup carries the right number for both files")


def front_matter(text):
    """A strict reader: one 'key: value' on each line. Returns (values, problems)."""
    lines = text.split("\n")
    if lines[0] != "---":
        return {}, ["the first line is not ---"]
    if "---" not in lines[1:]:
        return {}, ["the front matter has no closing ---"]
    values, bad = {}, []
    for line in lines[1:lines.index("---", 1)]:
        m = re.match(r"([A-Za-z][\w-]*): (\S.*)$", line)
        if not m:
            bad.append("front matter line is not 'key: value': %r" % line[:60])
            continue
        key, raw = m.group(1), m.group(2).rstrip()
        if key in values:
            bad.append("%s appears twice" % key)
        quoted = False
        value = raw
        if raw[0] == '"':
            try:
                value, quoted = json.loads(raw), True
            except ValueError:
                bad.append("%s: the double quotes are not closed or not escaped" % key)
        elif raw[0] == "'":
            if re.fullmatch(r"'(?:[^']|'')*'", raw):
                value, quoted = raw[1:-1].replace("''", "'"), True
            else:
                bad.append("%s: the single quotes are not closed or not doubled" % key)
        elif re.search(r":(\s|$)|\s#", raw) or raw[0] in "[]{}>|*&!%#@`,?-":
            bad.append("%s: put the value in quotes" % key)
        values[key] = (value, quoted)
    return values, bad


def check_skills(kit, rep):
    bad = []
    skills = [f for f in kit.files if f.endswith("/SKILL.md")]
    if not skills:
        bad.append("no SKILL.md found")
    folders = {f.rsplit("/", 1)[0] for f in kit.files
               if re.match(r"(?:.*/)?skills/[^/]+/", f)}
    for d in sorted(folders):
        if re.search(r"(?:^|/)skills/[^/]+$", d) and d + "/SKILL.md" not in kit.fileset:
            bad.append("%s has no SKILL.md" % d)
    for f in skills:
        values, problems = front_matter(kit.text(f))
        bad += ["%s: %s" % (f, p) for p in problems]
        folder = f.split("/")[-2]
        name = values.get("name", ("", False))[0]
        if name != folder:
            bad.append("%s: name is %r, the folder is %r" % (f, name, folder))
        if len(name) > NAME_LIMIT or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name or "-"):
            bad.append("%s: name must be small letters, digits and single hyphens, at most %d"
                       % (f, NAME_LIMIT))
        if "description" not in values:
            bad.append("%s: no description" % f)
            continue
        desc, quoted = values["description"]
        if not quoted:
            bad.append("%s: the description is not in quotes" % f)
        if "{{" in desc:
            bad.append("%s: the description still has {{ }}" % f)
        if len(desc) > DESC_LIMIT:
            bad.append("%s: the description has %d characters, the limit is %d"
                       % (f, len(desc), DESC_LIMIT))
    rep.add("skills", bad, "%d SKILL.md files have a strict front matter" % len(skills))


PLACEHOLDER = {"you", "yourname", "your-name", "name", "user", "username", "tu", "nome",
               "tuonome", "utente", "example", "esempio", "shared"}
HOME = re.compile(r"(?<![\w.~-])(?:/Volumes/[^/]+)?/(?:Users|home)/([^/\s`\"')\],;]+)")
WIN_HOME = re.compile(r"\b[A-Za-z]:\\Users\\([^\\\s`\"')]+)")
EMAIL = re.compile(r"[\w.+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")
IPV4 = re.compile(r"(?<![\w.])(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})(?![\w.]*\d)")
HOST = re.compile(r"(?<![\w.*$/-])[A-Za-z0-9][\w-]*(?:\.[\w-]+)*\.(?:local|lan|internal|ts\.net|home\.arpa)\b(?![\w(]|\.\w|-)")
KEYS = [("an API key", r"\bsk-[A-Za-z0-9_-]{16,}"),
        ("a GitHub token", r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})"),
        ("an AWS key", r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
        ("a Google key", r"\bAIza[0-9A-Za-z_-]{30,}"),
        ("a Slack token", r"\bxox[abeprs]-[0-9A-Za-z-]{10,}"),
        ("a Stripe key", r"\b[rs]k_(?:live|test)_[0-9A-Za-z]{16,}"),
        ("a signed token", r"\beyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]{5,}"),
        ("a private key", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
        ("a password or key value", r"(?i)\b(?:password|passwd|api[_-]?key|secret|token)\s*[=:]\s*[\"']?(?=[^\"'\s]*\d)[^\"'\s<>{}$()\[\]]{8,}"),
        ("an IBAN", r"\bIT\d{2} ?[A-Z] ?(?:\d ?){10}(?:[0-9A-Z] ?){12}\b"),
        ("an Italian tax code", r"\b[A-Z]{6}\d{2}[A-EHLMPRST]\d{2}[A-Z]\d{3}[A-Z]\b")]
KEYS = [(what, re.compile(rx)) for what, rx in KEYS]


PRIVATE_LINK = re.compile(r"(?:drive|docs)\.google\.com/\S*/d/|claude\.ai/(?:artifact|chat|share|project|code)/|dropbox\.com/s", re.I)


def png_text(raw):
    """Text hidden in a PNG picture (author, path, software)."""
    out, pos = [], 8
    while pos + 8 <= len(raw):
        size = int.from_bytes(raw[pos:pos + 4], "big")
        kind, body = raw[pos + 4:pos + 8], raw[pos + 8:pos + 8 + size]
        if kind in (b"tEXt", b"iTXt", b"eXIf"):
            out.append(body.decode("latin-1"))
        elif kind == b"zTXt":
            try:
                out.append(zlib.decompress(body.split(b"\0", 1)[1][1:]).decode("latin-1"))
            except (zlib.error, IndexError):
                out.append("")
        pos += 12 + size
        if kind == b"IEND":
            break
    if raw[pos:]:
        out.append(raw[pos:].decode("latin-1"))
    return "\n".join(out)


def private_bits(line):
    found = []
    no_url = URL.sub(" ", line)
    for name in HOME.findall(no_url) + WIN_HOME.findall(no_url):
        if name[0] in "<{$[…*." or name.lower() in PLACEHOLDER:
            continue
        found.append("a home folder path")
    if re.search(r" HD/(?:Users|home)/(?![<{$])", line):
        found.append("a home folder path")
    for mail in EMAIL.findall(line):
        if mail.rpartition("@")[2].lower() != "example.com":
            found.append("an e-mail address that is not at example.com")
    for parts in IPV4.findall(line):
        a, b, c, d = map(int, parts)
        if max(a, b, c, d) < 256 and a not in (0, 127):
            found.append("a network address")
    if HOST.search(line):
        found.append("a private computer name")
    if PRIVATE_LINK.search(line):
        found.append("a link to a private document")
    found += [what for what, rx in KEYS if rx.search(line)]
    return found


def check_private(kit, rep):
    bad, read = [], 0
    for f in kit.files:
        end = PurePosixPath(f).suffix.lower()
        if end == ".png":
            text = png_text((kit.root / f).read_bytes())
        elif end == ".zip":
            if f != KIT_ZIP:
                bad.append("%s: a ZIP that no check reads, remove it" % f)
            continue        # read by the zip check
        elif end in TEXT_ENDS or PurePosixPath(f).name.startswith("."):
            text = kit.text(f)
        else:
            bad.append("%s: this file type is not read here, look at it by hand" % f)
            continue
        read += 1
        for number, line in enumerate(text.splitlines(), 1):
            # The text itself is not printed: it may be the secret.
            bad += ["%s:%d has %s" % (f, number, what) for what in private_bits(line)]
    bad += ["%s is not UTF-8 text" % f for f in kit.not_utf8]
    rep.add("private data", bad, "%d files read; no key, e-mail, home path, network address, computer name or private link found. "
            "Names of people, phone numbers, projects and file names are not checked: read them yourself" % read)


def check_zip(kit, rep):
    if KIT_ZIP not in kit.fileset:
        rep.add("kit-setup.zip", [], "%s is not there yet, nothing to compare" % KIT_ZIP)
        return
    bad = []
    want = {f[len("skills/"):]: (kit.root / f).read_bytes()
            for f in kit.files if f.startswith("skills/kit-setup/")}
    try:
        with zipfile.ZipFile(kit.root / KIT_ZIP) as z:
            names = [n for n in z.namelist() if n != "kit-setup/"]
            if z.comment:
                bad.append("the ZIP has a comment")
            have = {n: z.read(n) for n in names}
        if len(names) != len(set(names)):
            bad.append("the ZIP holds the same name twice")
        bad += ["%s is not in the ZIP" % n for n in sorted(set(want) - set(have))]
        bad += ["the ZIP holds %s, which is not in skills/" % n for n in sorted(set(have) - set(want))]
        bad += ["%s in the ZIP differs from skills/%s" % (n, n)
                for n in sorted(set(want) & set(have)) if want[n] != have[n]]
    except (zipfile.BadZipFile, RuntimeError, OSError) as err:
        bad.append("the ZIP cannot be read (%s)" % err)
    rep.add("kit-setup.zip", bad, "equal to skills/kit-setup, %d file(s)" % len(want))


PRICE = re.compile(r"(?:[$€£]|\b(?:USD|EUR|US\$))\s?\d|\b\d+(?:[.,]\d+)*\s?(?:USD\b|EUR\b|euros?\b|dollars?\b|dollari\b|[€$£])", re.I)


def check_prices(kit, rep):
    bad, count = [], 0
    for f in kit.md():
        if in_list(f, HISTORY):
            continue
        words = PRICE_WORDS[1] if f.endswith(".it.md") else PRICE_WORDS[0]
        table = None        # None: no table; True: a table of prices; False: another table
        for number, line, code in md_lines(kit.text(f)):
            row = line.startswith("|") and not code
            if not row:
                table = None
            elif table is None:
                table = bool(re.search(r"\b(?:USD|EUR|price|prezzo)\b|[$€]", line, re.I))
                continue
            elif re.fullmatch(r"[|:\-\s]+", line):
                continue
            if (row and table) or PRICE.search(URL.sub("", line)):
                count += 1
                if words not in line:
                    bad.append("%s:%d has a price without the words \"%s\"" % (f, number, words))
    rep.add("prices", bad, "%d price lines, all marked as not proven" % count)


def check_packaging(kit, rep):
    bad, versions = [], {}

    def load(f):
        try:
            return json.loads(kit.text(f))
        except KeyError:
            return None
        except (ValueError, OSError) as err:
            bad.append("%s cannot be read as JSON (%s)" % (f, err))

    market = load(".claude-plugin/marketplace.json") or {}
    for entry in market.get("plugins", []):
        base = join("", str(entry.get("source", "")))
        file = join(base or "", ".claude-plugin/plugin.json")
        if base is None or file not in kit.fileset:
            bad.append("marketplace.json: no plugin.json at %s" % entry.get("source"))
            continue
        plugin = load(file) or {}
        if plugin.get("name") != entry.get("name"):
            bad.append("%s: the name differs from marketplace.json" % file)
        if plugin.get("description") != entry.get("description"):
            bad.append("%s: the description differs from marketplace.json" % file)
        icon = plugin.get("icon")
        if icon and join(base, icon) not in kit.fileset:
            bad.append("%s: icon %s is not there" % (file, icon))
        versions[file] = plugin.get("version")
        said = set(re.findall(r"(?<![\w-])/([a-z][a-z-]+)\b", plugin.get("description", "")))
        here = {f.split("/")[-2] for f in kit.files
                if re.fullmatch(re.escape(base + "/" if base else "") + r"skills/[^/]+/SKILL\.md", f)}
        if here - said:
            bad.append("%s: the description does not name %s" % (file, ", ".join(sorted(here - said))))
    if not versions:
        bad.append("no plugin found")
    if len(set(versions.values())) > 1:
        bad.append("the plugins have different versions: %s" % versions)
    for f in kit.files:
        if f.endswith(".plist"):
            try:
                plistlib.loads((kit.root / f).read_bytes())
            except Exception as err:
                bad.append("%s is not a valid plist (%s)" % (f, err))
    rep.add("packaging", bad, "%d plugins, version %s" % (len(versions), "".join(set(map(str, versions.values())))))


def check_leftovers(kit, rep):
    bad = ["%s must not be in a release" % j for j in kit.junk]
    bad += ["%s is a link to another place, use a real file" % s for s in kit.links_out]
    marks = re.compile(r"\b(?:TO" + "DO|FIX" + r"ME)\b")
    old = re.compile(r"\bkit v[012][a-z]?(?:\.\d+)?\b")
    for f in kit.md() + [f for f in kit.files if f.endswith((".sh", ".plist"))]:
        for number, line in enumerate(kit.text(f).splitlines(), 1):
            if marks.search(line):
                bad.append("%s:%d still has a work mark" % (f, number))
            if number <= 6 and not in_list(f, HISTORY) and old.search(line):
                bad.append("%s:%d has an old version label" % (f, number))
    rep.add("leftovers", bad, "no work marks, old labels in headers, links or junk files")


CHECKS = (check_twins, check_copies, check_links, check_core, check_watcher, check_skills,
          check_private, check_zip, check_prices, check_packaging, check_leftovers)


def run(root):
    kit, rep = Kit(root), Report()
    for check in CHECKS:
        check(kit, rep)
    return rep


# ---------------------------------------------------------------- self-test

def fake_kit(root):
    """A very small kit that passes every check."""
    def put(rel, text):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    for en in BILINGUAL:
        for f, title in ((en, "Title"), (en[:-3] + ".it.md", "Titolo")):
            put(f, "# %s\n\n- one\n- two\n\n## Two\n\n| a | b |\n|---|---|\n| 1 | 2 |\n" % title)
    for f, page in COPY_PAGES.items():
        put(page, "# Copy\n\n```text\n" + (root / f).read_text(encoding="utf-8").rstrip("\n") + "\n```\n")
    put("README.md", "# Title\n\n- [costs](setup-kit/costs/costs.md#two)\n- `skills/check/`\n\n## Two\n\n| a | b |\n|---|---|\n| 1 | 2 |\n")
    for f, words in (("setup-kit/costs/costs.md", PRICE_WORDS[0]), ("setup-kit/costs/costs.it.md", PRICE_WORDS[1])):
        put(f, "# T\n\n- one\n- two\n\n## Two\n\n| Plan | USD |\n|---|---|\n| A | 20 (%s) |\n" % words)
    put(SAFETY + "/CORE_always-on.md", (root / CORE_EN).read_text(encoding="utf-8"))
    for name in ("check", "kit-setup"):
        put("skills/%s/SKILL.md" % name, "---\nname: %s\ndescription: \"Use when: /%s\"\n---\n# %s\n" % (name, name, name))
    put("watcher/health.sh", "echo ok\n")
    put("watcher/health-watcher.plist", plistlib.dumps({"Label": "x"}).decode())
    kit = Kit(root)
    with open(root / "skills/kit-setup/SKILL.md", "a", encoding="utf-8") as h:
        h.write("".join("%s %s\n" % (sha(kit, "watcher/" + n), n) for n in WATCHER))
    put(APPROVED, "".join("%s  %s\n" % (sha(kit, f), f) for f in (CORE_EN, CORE_IT)))
    put(SAFETY + "/skills/check/SKILL.md", (root / "skills/check/SKILL.md").read_text(encoding="utf-8"))
    entries = []
    for name, base, desc in (("kit", "", "Has /check and /kit-setup."), ("safe", SAFETY + "/", "Has /check.")):
        put(base + ".claude-plugin/plugin.json", json.dumps({"name": name, "version": "1", "description": desc}))
        entries.append({"name": name, "source": "./" + base, "description": desc})
    put(".claude-plugin/marketplace.json", json.dumps({"name": "m", "plugins": entries}))
    (root / "ready-to-upload").mkdir()
    with zipfile.ZipFile(root / KIT_ZIP, "w") as z:
        z.write(root / "skills/kit-setup/SKILL.md", "kit-setup/SKILL.md")


def faults():
    """(check that must fail, what is planted, how)"""
    def add(f, text):
        def do(root):
            p = root / f
            p.parent.mkdir(parents=True, exist_ok=True)
            with open(p, "a", encoding="utf-8") as h:
                h.write(text)
        return do

    def swap(f, old, new):
        def do(root):
            text = (root / f).read_text(encoding="utf-8")
            assert old in text, (f, old)
            (root / f).write_text(text.replace(old, new, 1), encoding="utf-8")
        return do

    def drop(f):
        return lambda root: (root / f).unlink()

    def zip_extra(root):
        with zipfile.ZipFile(root / KIT_ZIP, "a") as z:
            z.writestr("__MACOSX/x", "x")

    def picture(root):
        body = b"Author\0/Users/" + b"mario/kit"
        chunk = len(body).to_bytes(4, "big") + b"tEXt" + body + b"\0\0\0\0"
        (root / "docs/p.png").write_bytes(b"\x89PNG\r\n\x1a\n" + chunk)

    def empty_core(root):
        for f in (CORE_EN, SAFETY + "/CORE_always-on.md"):
            (root / f).write_text("")

    def zip_comment(root):
        with zipfile.ZipFile(root / KIT_ZIP, "a") as z:
            z.comment = b"x"

    def picture_tail(root):
        end = b"\0\0\0\0IEND\xaeB`\x82"
        (root / "docs/p.png").write_bytes(b"\x89PNG\r\n\x1a\n" + end + b"mario@" + b"rossi.it")

    skill = "skills/kit-setup/SKILL.md"
    doc, doc_it = "docs/README.md", "docs/README.it.md"
    at = "@"
    return [
        ("twins", "an Italian page is missing", drop(doc_it)),
        ("twins", "an extra heading in Italian", add(doc_it, "\n## Tre\n")),
        ("twins", "a list item only in English", add(doc, "\n- three\n")),
        ("twins", "a table row only in Italian", add(doc_it, "| 3 | 4 |\n")),
        ("twins", "a heading of another level", swap(doc_it, "## Two", "### Two")),
        ("twins", "a new page on neither list", add("docs/new.md", "# New\n")),
        ("plugin copies", "the core copy differs", add(SAFETY + "/CORE_always-on.md", "x")),
        ("plugin copies", "an extra file in the check copy", add(SAFETY + "/skills/check/a.md", "x")),
        ("plugin copies", "the check copy is missing", drop(SAFETY + "/skills/check/SKILL.md")),
        ("links", "a link to a missing file", add(doc, "[x](gone.md)\n")),
        ("links", "a link to a missing heading", add(doc, "[x](../README.md#gone)\n")),
        ("links", "a link that leaves the kit", add(doc, "[x](../../x.md)\n")),
        ("links", "a missing path in backticks", add(doc, "See `skills/gone/`.\n")),
        ("links", "a missing path in plain text", add(doc, "Open setup-kit/rules/GONE.md now.\n")),
        ("links", "a missing file name in backticks", add(doc, "Open `gone.zip`.\n")),
        ("links", "a web address of a missing kit file", add(doc, "https://github.com/%s/blob/main/GONE.md\n" % REPO)),
        ("core text", "the Italian core is too long", add(CORE_IT, "x" * CORE_LIMIT)),
        ("core text", "the core and its copy are empty", empty_core),
        ("core text", "one word changed in the Italian core", swap(CORE_IT, "Titolo", "Titoli")),
        ("core text", "no list of approved texts", drop(APPROVED)),
        ("core text", "one word changed in the copy page", swap(COPY_PAGES[CORE_IT], "- one", "- onX")),
        ("watcher numbers", "the script changed after the skill", add("watcher/health.sh", "rm x\n")),
        ("watcher numbers", "a number missing in the skill", swap(skill, " health.sh", " x.sh")),
        ("skills", "a description without quotes", swap(skill, '"Use when: /kit-setup"', "Use when: x")),
        ("skills", "a plain description without quotes", swap(skill, '"Use when: /kit-setup"', "Use it")),
        ("skills", "quotes that do not close", swap(skill, 'kit-setup"', "kit-setup")),
        ("skills", "a name that is not the folder", swap(skill, "name: kit-setup", "name: setup")),
        ("skills", "a placeholder in a description", swap(skill, "Use when", "Use {{X}} when")),
        ("skills", "a description over two lines", swap(skill, "Use when: ", "Use when:\n  ")),
        ("skills", "no closing line", swap(skill, "\n---\n#", "\n#")),
        ("private data", "a home folder path", add(doc, "/Users/" + "mario/Documents\n")),
        ("private data", "a Linux home path in a script", add("watcher/a.sh", "cd /home/" + "mario\n")),
        ("private data", "an e-mail address", add(doc, "mario" + at + "rossi.it\n")),
        ("private data", "a look-alike of example.com", add(doc, "a" + at + "example.com.evil.org\n")),
        ("private data", "an API key", add("watcher/a.sh", "K=sk-" + "a1B2" * 6 + "\n")),
        ("private data", "a private key", add(doc, "-----BEGIN " + "PRIVATE KEY-----\n")),
        ("private data", "a private network address", add(doc, "192.168." + "1.20\n")),
        ("private data", "a private computer name", add(doc, "ssh marios-mac." + "local\n")),
        ("private data", "a path inside a picture", picture),
        ("private data", "text after the end of a picture", picture_tail),
        ("private data", "a public network address", add(doc, "81.2." + "69.160\n")),
        ("private data", "a link to a private document", add(doc, "https://docs.google.com/document" + "/d/1aB\n")),
        ("private data", "a password without quotes", add(doc, "password: " + "Sup3r" + "Secret99x\n")),
        ("private data", "a second ZIP", lambda root: shutil.copy(root / KIT_ZIP, root / "docs/x.zip")),
        ("private data", "a file type it cannot read", add("docs/a.docx", "x")),
        ("kit-setup.zip", "the skill changed after the ZIP was made", add(skill, "new\n")),
        ("kit-setup.zip", "an extra file in the ZIP", zip_extra),
        ("kit-setup.zip", "a comment in the ZIP", zip_comment),
        ("kit-setup.zip", "a broken ZIP", lambda root: (root / KIT_ZIP).write_bytes(b"no")),
        ("prices", "a price in a sentence", add(doc, "It costs $20.\n")),
        ("prices", "an Italian price with the English words", add(doc_it, "Costa 20 euro (%s).\n" % PRICE_WORDS[0])),
        ("prices", "a table row without the words", add("setup-kit/costs/costs.md", "| B | 30 |\n")),
        ("packaging", "two versions", swap(".claude-plugin/plugin.json", '"1"', '"2"')),
        ("packaging", "a skill the description does not name", swap(".claude-plugin/plugin.json", " and /kit-setup", "")),
        ("packaging", "an icon that is not there", swap(".claude-plugin/plugin.json", '"version"', '"icon": "./i.png", "version"')),
        ("packaging", "broken JSON", add(".claude-plugin/plugin.json", "}")),
        ("packaging", "a broken job file", add("watcher/health-watcher.plist", "<")),
        ("leftovers", "a work mark", add(doc, "TO" + "DO: finish\n")),
        ("leftovers", "an old version label", swap(doc, "# Title", "# Title (kit v2c)")),
        ("leftovers", "a Finder file", add("docs/.DS_Store", "x")),
    ]


HARMLESS = ("Write to anna@example.com. Your folder: /Users/<you>/Documents, /Users/you/x, $HOME/x.\n"
            "The server is at 127.0.0.1. Version 10.2.3. `settings.local.json`, `*.local.md`.\n"
            "https://www.example.org/home/docweb/12 and `POSTOFFICE/_KIT/local-rules.md`.\n"
            "`/check` writes `000_ACTIVITY_LOG.txt`; upload `check.zip`.\n\n```\n# not a heading\n- not a list\n```\n")


def selftest():
    failed = 0
    with tempfile.TemporaryDirectory(prefix="kit-check-") as tmp:
        base = Path(tmp) / "base"
        base.mkdir()
        fake_kit(base)
        for f in ("docs/README.md", "docs/README.it.md"):
            with open(base / f, "a", encoding="utf-8") as h:
                h.write("\n" + HARMLESS)
        clean = run(base)
        print("%s  the clean fake kit gives no FAIL" % ("PASS" if not clean.failed else "FAIL"))
        if clean.failed:
            failed += 1
            print("\n".join("      " + x for x in clean.lines if x.startswith("FAIL")))
        plan = faults()
        for number, (check, what, plant) in enumerate(plan):
            root = Path(tmp) / str(number)
            shutil.copytree(base, root)
            plant(root)
            caught = bool(run(root).fails[check])
            failed += not caught
            print("%s  [%s] %s" % ("PASS" if caught else "FAIL", check, what))
            shutil.rmtree(root)
    print("\nSelf-test: %d planted faults, %d problem(s)." % (len(plan), failed))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description="Check the kit before a release. It only reads.")
    ap.add_argument("--root", default=".", help="the kit's folder (default: this one)")
    ap.add_argument("--selftest", action="store_true", help="test the checker with planted faults")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if not (Path(args.root) / "setup-kit").is_dir():
        print("FAIL  this is not the kit's folder: open the folder that holds README.md and setup-kit/")
        return 1
    rep = run(args.root)
    print("\n".join(rep.lines))
    print("\n%s: %d problem(s)." % ("FAIL" if rep.failed else "PASS", rep.failed))
    return 1 if rep.failed else 0


if __name__ == "__main__":
    sys.exit(main())
