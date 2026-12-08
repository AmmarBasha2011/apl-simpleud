"""مولّد تلقائياً — مكتبة simpleud لـ APL.

مكتبة simpleud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simpleud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLEUD_FUNCS = {
    "سيمبليود_وبلودير_ملف_وبلودير_دونلودير": "simpleud.uploader.FileUploaderDownloader",
    "سيمبليود_وبلودير_ملف_وبلودير_دونلودير_اسينك_دونلود": "simpleud.uploader.FileUploaderDownloader.async_download",
    "سيمبليود_وبلودير_ملف_وبلودير_دونلودير_اسينك_وبلود": "simpleud.uploader.FileUploaderDownloader.async_upload",
    "سيمبليود_وبلودير_ملف_وبلودير_دونلودير_دونلود": "simpleud.uploader.FileUploaderDownloader.download",
    "سيمبليود_وبلودير_ملف_وبلودير_دونلودير_وبلود": "simpleud.uploader.FileUploaderDownloader.upload",
}

SIMPLEUD_CONSTS = {
}

IMPORT_MODULES = ['simpleud', 'simpleud.uploader']
IMPORT_CHECK = r"(?<![\w.])(?:simpleud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLEUD_HELP = [
    "# simpleud - مكتبة simpleud للغة APL",
]

_SIMPLEUD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simpleud_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLEUD_CONSTS:
        return SIMPLEUD_CONSTS[word]
    if word in SIMPLEUD_FUNCS:
        return SIMPLEUD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLEUD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLEUD_TOKEN.sub(_simpleud_replace, text)
