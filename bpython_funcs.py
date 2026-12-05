"""مولّد تلقائياً — مكتبة bpython لـ APL.

مكتبة bpdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bpdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BPYTHON_FUNCS = {
    "بدب_بم": "bpdb.pm",
    "بدب_بوست_مورتيم": "bpdb.post_mortem",
    "بدب_ديبوجير_B_بدب": "bpdb.debugger.BPdb",
    "بدب_ديبوجير_B_بدب_بوستلوب": "bpdb.debugger.BPdb.postloop",
    "بدب_ديبوجير_B_بدب_دو_B": "bpdb.debugger.BPdb.do_B",
    "بدب_ديبوجير_B_بدب_دو_بيثون": "bpdb.debugger.BPdb.do_Bpython",
    "بدب_ديبوجير_B_بدب_هيلب_B": "bpdb.debugger.BPdb.help_B",
    "بدب_ديبوجير_B_بدب_هيلب_بيثون": "bpdb.debugger.BPdb.help_Bpython",
    "بدب_ضبط_تراك": "bpdb.set_trace",
    "بدب_مين": "bpdb.main",
}

BPYTHON_CONSTS = {
}

IMPORT_MODULES = ['bpdb', 'bpdb.debugger']
IMPORT_CHECK = r"(?<![\w.])(?:bpdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BPYTHON_HELP = [
    "# bpython - مكتبة bpdb للغة APL",
]

_BPYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bpython_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BPYTHON_CONSTS:
        return BPYTHON_CONSTS[word]
    if word in BPYTHON_FUNCS:
        return BPYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BPYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BPYTHON_TOKEN.sub(_bpython_replace, text)
