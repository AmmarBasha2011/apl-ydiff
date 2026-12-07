"""مولّد تلقائياً — مكتبة ydiff لـ APL.

مكتبة ydiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ydiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YDIFF_FUNCS = {
    "يديف_ديف_بارسير": "ydiff.DiffParser",
    "يديف_ديف_بارسير_بارس": "ydiff.DiffParser.parse",
    "يديف_ديف_ماركير": "ydiff.DiffMarker",
    "يديف_ديف_ماركير_ماركوب": "ydiff.DiffMarker.markup",
    "يديف_ماركوب_إلى_باجير": "ydiff.markup_to_pager",
    "يديف_هونك": "ydiff.Hunk",
    "يديف_هونك_ألحق": "ydiff.Hunk.append",
    "يديف_هونك_مديف": "ydiff.Hunk.mdiff",
    "يديف_هونك_هل_كومبليتيد": "ydiff.Hunk.is_completed",
    "يديف_ونيفيد_ديف": "ydiff.UnifiedDiff",
    "يديف_ونيفيد_ديف_بارس_هونك_سطر": "ydiff.UnifiedDiff.parse_hunk_line",
    "يديف_ونيفيد_ديف_بارس_هونك_ميتا": "ydiff.UnifiedDiff.parse_hunk_meta",
    "يديف_ونيفيد_ديف_هل_بيناري_ديفير": "ydiff.UnifiedDiff.is_binary_differ",
    "يديف_ونيفيد_ديف_هل_جديد": "ydiff.UnifiedDiff.is_new",
    "يديف_ونيفيد_ديف_هل_جديد_مسار": "ydiff.UnifiedDiff.is_new_path",
    "يديف_ونيفيد_ديف_هل_فقط_ين_دير": "ydiff.UnifiedDiff.is_only_in_dir",
    "يديف_ونيفيد_ديف_هل_كومون": "ydiff.UnifiedDiff.is_common",
    "يديف_ونيفيد_ديف_هل_هونك_ميتا": "ydiff.UnifiedDiff.is_hunk_meta",
    "يديف_ونيفيد_ديف_هل_ولد": "ydiff.UnifiedDiff.is_old",
    "يديف_ونيفيد_ديف_هل_ولد_مسار": "ydiff.UnifiedDiff.is_old_path",
    "يديف_ونيفيد_ديف_هل_يوف": "ydiff.UnifiedDiff.is_eof",
}

YDIFF_CONSTS = {
}

IMPORT_MODULES = ['ydiff']
IMPORT_CHECK = r"(?<![\w.])(?:ydiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YDIFF_HELP = [
    "# ydiff - مكتبة ydiff للغة APL",
]

_YDIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ydiff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YDIFF_CONSTS:
        return YDIFF_CONSTS[word]
    if word in YDIFF_FUNCS:
        return YDIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YDIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YDIFF_TOKEN.sub(_ydiff_replace, text)
