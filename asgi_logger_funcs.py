"""مولّد تلقائياً — مكتبة asgi_logger لـ APL.

مكتبة asgi_logger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asgi_logger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASGI_LOGGER_FUNCS = {
    "اسجي_لوجير_ميدليوار_اكسيس_سجل_اتومس": "asgi_logger.middleware.AccessLogAtoms",
    "اسجي_لوجير_ميدليوار_اكسيس_لوجير_ميدليوار": "asgi_logger.middleware.AccessLoggerMiddleware",
    "اسجي_لوجير_ميدليوار_اكسيس_لوجير_ميدليوار_سجل": "asgi_logger.middleware.AccessLoggerMiddleware.log",
    "اسجي_لوجير_ميدليوار_اكسيس_معلومات": "asgi_logger.middleware.AccessInfo",
    "اسجي_لوجير_وتيلس_جلب_كلينت_ادر": "asgi_logger.utils.get_client_addr",
    "اسجي_لوجير_وتيلس_جلب_مسار_ويث_كويري_نص": "asgi_logger.utils.get_path_with_query_string",
}

ASGI_LOGGER_CONSTS = {
    "اسجي_لوجير_ميدليوار_اكسيس_لوجير_ميدليوار_افتراضي_فورمات": "asgi_logger.middleware.AccessLoggerMiddleware.DEFAULT_FORMAT",
}

IMPORT_MODULES = ['asgi_logger', 'asgi_logger.middleware', 'asgi_logger.utils']
IMPORT_CHECK = r"(?<![\w.])(?:asgi_logger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASGI_LOGGER_HELP = [
    "# asgi_logger - مكتبة asgi_logger للغة APL",
]

_ASGI_LOGGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asgi_logger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASGI_LOGGER_CONSTS:
        return ASGI_LOGGER_CONSTS[word]
    if word in ASGI_LOGGER_FUNCS:
        return ASGI_LOGGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASGI_LOGGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASGI_LOGGER_TOKEN.sub(_asgi_logger_replace, text)
