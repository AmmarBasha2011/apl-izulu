"""مولّد تلقائياً — مكتبة izulu لـ APL.

مكتبة izulu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية izulu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IZULU_FUNCS = {
    "يزولو_تولس_خطأ_سلسلة": "izulu.tools.error_chain",
    "يزولو_تولس_خطأ_فرّغ_قاموس": "izulu.tools.ErrorDumpDict",
    "يزولو_تولس_سوبريس": "izulu.tools.suppress",
    "يزولو_تولس_فرّغ": "izulu.tools.dump",
    "يزولو_روت_توجليس": "izulu.root.Toggles",
    "يزولو_روت_خطأ": "izulu.root.Error",
    "يزولو_روت_خطأ_اس_قاموس": "izulu.root.Error.as_dict",
    "يزولو_روت_خطأ_اس_كوارجس": "izulu.root.Error.as_kwargs",
    "يزولو_روت_خطأ_اس_نص": "izulu.root.Error.as_str",
    "يزولو_روت_فاكتوري": "izulu.root.factory",
}

IZULU_CONSTS = {
}

IMPORT_MODULES = ['izulu', 'izulu.root', 'izulu.tools']
IMPORT_CHECK = r"(?<![\w.])(?:izulu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IZULU_HELP = [
    "# izulu - مكتبة izulu للغة APL",
]

_IZULU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _izulu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IZULU_CONSTS:
        return IZULU_CONSTS[word]
    if word in IZULU_FUNCS:
        return IZULU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IZULU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IZULU_TOKEN.sub(_izulu_replace, text)
