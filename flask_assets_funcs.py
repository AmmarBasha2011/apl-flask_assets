"""مولّد تلقائياً — مكتبة flask_assets لـ APL.

مكتبة flask_assets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_assets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_ASSETS_FUNCS = {
    "فلاسك_اسيتس_جلب_ستاتيك_فولدير": "flask_assets.get_static_folder",
    "فلاسك_اسيتس_جينجا_2_صفّي": "flask_assets.Jinja2Filter",
    "فلاسك_اسيتس_جينجا_2_صفّي_ينبوت": "flask_assets.Jinja2Filter.input",
    "فلاسك_اسيتس_فلاسك_إعداد_ستوراج": "flask_assets.FlaskConfigStorage",
    "فلاسك_اسيتس_فلاسك_إعداد_ستوراج_ضبط_افتراضي": "flask_assets.FlaskConfigStorage.setdefault",
    "فلاسك_اسيتس_فلاسك_ريسولفير": "flask_assets.FlaskResolver",
    "فلاسك_اسيتس_فلاسك_ريسولفير_ريسولف_اوتبوت_إلى_مسار": "flask_assets.FlaskResolver.resolve_output_to_path",
    "فلاسك_اسيتس_فلاسك_ريسولفير_ريسولف_اوتبوت_إلى_ورل": "flask_assets.FlaskResolver.resolve_output_to_url",
    "فلاسك_اسيتس_فلاسك_ريسولفير_ريسولف_ساورك_إلى_ورل": "flask_assets.FlaskResolver.resolve_source_to_url",
    "فلاسك_اسيتس_فلاسك_ريسولفير_سيرتش_فور_ساورك": "flask_assets.FlaskResolver.search_for_source",
    "فلاسك_اسيتس_فلاسك_ريسولفير_قسّم_بريفيكس": "flask_assets.FlaskResolver.split_prefix",
    "فلاسك_اسيتس_فلاسك_ريسولفير_كونفيرت_عنصر_إلى_فلاسك_ورل": "flask_assets.FlaskResolver.convert_item_to_flask_url",
    "فلاسك_اسيتس_فلاسك_ريسولفير_وس_ويباسيتس_سيستيم_فور_اوتبوت": "flask_assets.FlaskResolver.use_webassets_system_for_output",
    "فلاسك_اسيتس_فلاسك_ريسولفير_وس_ويباسيتس_سيستيم_فور_ساورسيس": "flask_assets.FlaskResolver.use_webassets_system_for_sources",
    "فلاسك_اسيتس_ينفيرونمينت": "flask_assets.Environment",
    "فلاسك_اسيتس_ينفيرونمينت_جلب_ديريكتوري": "flask_assets.Environment.get_directory",
    "فلاسك_اسيتس_ينفيرونمينت_جلب_ورل": "flask_assets.Environment.get_url",
    "فلاسك_اسيتس_ينفيرونمينت_ضبط_ديريكتوري": "flask_assets.Environment.set_directory",
    "فلاسك_اسيتس_ينفيرونمينت_ضبط_ورل": "flask_assets.Environment.set_url",
    "فلاسك_اسيتس_ينفيرونمينت_فروم_مودول": "flask_assets.Environment.from_module",
    "فلاسك_اسيتس_ينفيرونمينت_فروم_يامل": "flask_assets.Environment.from_yaml",
    "فلاسك_اسيتس_ينفيرونمينت_ينيت_اب": "flask_assets.Environment.init_app",
}

FLASK_ASSETS_CONSTS = {
}

IMPORT_MODULES = ['flask_assets']
IMPORT_CHECK = r"(?<![\w.])(?:flask_assets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_ASSETS_HELP = [
    "# flask_assets - مكتبة flask_assets للغة APL",
]

_FLASK_ASSETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_assets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_ASSETS_CONSTS:
        return FLASK_ASSETS_CONSTS[word]
    if word in FLASK_ASSETS_FUNCS:
        return FLASK_ASSETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_ASSETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_ASSETS_TOKEN.sub(_flask_assets_replace, text)
