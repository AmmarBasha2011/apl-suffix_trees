"""مولّد تلقائياً — مكتبة suffix_trees لـ APL.

مكتبة suffix_trees للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية suffix_trees، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUFFIX_TREES_FUNCS = {
    "سوفيكس_تريس_S_تري_S_تري": "suffix_trees.STree.STree",
    "سوفيكس_تريس_S_تري_S_تري_ألحق": "suffix_trees.STree.STree.append",
    "سوفيكس_تريس_S_تري_S_تري_بويلد": "suffix_trees.STree.STree.build",
    "سوفيكس_تريس_S_تري_S_تري_جد": "suffix_trees.STree.STree.find",
    "سوفيكس_تريس_S_تري_S_تري_جد_كل": "suffix_trees.STree.STree.find_all",
    "سوفيكس_تريس_S_تري_S_تري_لكس": "suffix_trees.STree.STree.lcs",
    "سوفيكس_تريس_S_تري_S_تري_لكسم": "suffix_trees.STree.STree.lcsm",
}

SUFFIX_TREES_CONSTS = {
}

IMPORT_MODULES = ['suffix_trees', 'suffix_trees.STree']
IMPORT_CHECK = r"(?<![\w.])(?:suffix_trees)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUFFIX_TREES_HELP = [
    "# suffix_trees - مكتبة suffix_trees للغة APL",
]

_SUFFIX_TREES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _suffix_trees_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUFFIX_TREES_CONSTS:
        return SUFFIX_TREES_CONSTS[word]
    if word in SUFFIX_TREES_FUNCS:
        return SUFFIX_TREES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUFFIX_TREES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUFFIX_TREES_TOKEN.sub(_suffix_trees_replace, text)
