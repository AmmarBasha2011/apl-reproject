"""مولّد تلقائياً — مكتبة reproject لـ APL.

مكتبة reproject للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reproject، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPROJECT_FUNCS = {
    "ريبروجيكت_سفيريكال_ينتيرسيكت_سيتوب_باكاج_جلب_يكستينسيونس": "reproject.spherical_intersect.setup_package.get_extensions",
    "ريبروجيكت_وتيلس_اس_ترانسبارينت_رجب": "reproject.utils.as_transparent_rgb",
    "ريبروجيكت_وتيلس_بارس_اوتبوت_بروجيكتيون": "reproject.utils.parse_output_projection",
    "ريبروجيكت_وتيلس_بارس_ينبوت_بيانات": "reproject.utils.parse_input_data",
    "ريبروجيكت_وتيلس_بارس_ينبوت_شاب": "reproject.utils.parse_input_shape",
    "ريبروجيكت_وتيلس_بارس_ينبوت_ويغتس": "reproject.utils.parse_input_weights",
    "ريبروجيكت_وتيلس_هدو_إلى_نومبي_ميماب": "reproject.utils.hdu_to_numpy_memmap",
    "ريبروجيكت_وتيلس_هل_بنج": "reproject.utils.is_png",
    "ريبروجيكت_وتيلس_هل_جبيج": "reproject.utils.is_jpeg",
}

REPROJECT_CONSTS = {
    "ريبروجيكت_سفيريكال_ينتيرسيكت_سيتوب_باكاج_ريبروجيكت_ROOT": "reproject.spherical_intersect.setup_package.REPROJECT_ROOT",
}

IMPORT_MODULES = ['reproject', 'reproject.spherical_intersect.setup_package', 'reproject.utils']
IMPORT_CHECK = r"(?<![\w.])(?:reproject)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPROJECT_HELP = [
    "# reproject - مكتبة reproject للغة APL",
]

_REPROJECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reproject_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPROJECT_CONSTS:
        return REPROJECT_CONSTS[word]
    if word in REPROJECT_FUNCS:
        return REPROJECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPROJECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPROJECT_TOKEN.sub(_reproject_replace, text)
