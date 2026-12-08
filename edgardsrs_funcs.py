"""مولّد تلقائياً — مكتبة edgardsrs لـ APL.

مكتبة edgardsrs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية edgardsrs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EDGARDSRS_FUNCS = {
    "يدجاردسرس_مودول_يدجار_DSRS": "edgardsrs.module.EdgarDSRS",
    "يدجاردسرس_مودول_يدجار_DSRS_بروسيس_هتمل_ملف": "edgardsrs.module.EdgarDSRS.process_html_file",
    "يدجاردسرس_مودول_يدجار_DSRS_كلين_نويسي_نص": "edgardsrs.module.EdgarDSRS.clean_noisy_text",
    "يدجاردسرس_مودول_يدجار_DSRS_كلين_هتمل_كونتينت": "edgardsrs.module.EdgarDSRS.clean_html_content",
    "يدجاردسرس_مودول_يدجار_DSRS_يكستراكت_اند_فورمات_تابليس": "edgardsrs.module.EdgarDSRS.extract_and_format_tables",
}

EDGARDSRS_CONSTS = {
}

IMPORT_MODULES = ['edgardsrs', 'edgardsrs.module']
IMPORT_CHECK = r"(?<![\w.])(?:edgardsrs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EDGARDSRS_HELP = [
    "# edgardsrs - مكتبة edgardsrs للغة APL",
]

_EDGARDSRS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _edgardsrs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EDGARDSRS_CONSTS:
        return EDGARDSRS_CONSTS[word]
    if word in EDGARDSRS_FUNCS:
        return EDGARDSRS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EDGARDSRS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EDGARDSRS_TOKEN.sub(_edgardsrs_replace, text)
