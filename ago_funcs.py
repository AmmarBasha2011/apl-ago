"""مولّد تلقائياً — مكتبة ago لـ APL.

مكتبة ago للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ago، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGO_FUNCS = {
    "اجو_اجو_جلب_فرق_فروم_سوبجيكت": "ago.ago.get_delta_from_subject",
    "اجو_اجو_فرق_2_قاموس": "ago.ago.delta2dict",
    "اجو_اجو_فورمات_كومبونينتس": "ago.ago.format_components",
    "اجو_اجو_هومان": "ago.ago.human",
    "اجو_اجو_يكستراكت_كومبونينتس": "ago.ago.extract_components",
}

AGO_CONSTS = {
}

IMPORT_MODULES = ['ago', 'ago.ago']
IMPORT_CHECK = r"(?<![\w.])(?:ago)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGO_HELP = [
    "# ago - مكتبة ago للغة APL",
]

_AGO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ago_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGO_CONSTS:
        return AGO_CONSTS[word]
    if word in AGO_FUNCS:
        return AGO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGO_TOKEN.sub(_ago_replace, text)
