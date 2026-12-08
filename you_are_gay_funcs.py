"""مولّد تلقائياً — مكتبة you_are_gay لـ APL.

مكتبة fancy_text للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fancy_text، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YOU_ARE_GAY_FUNCS = {
    "فانسي_نص_مين_امسح_سكرين": "fancy_text.main.clear_screen",
    "فانسي_نص_مين_انيمات_نص": "fancy_text.main.animate_text",
    "فانسي_نص_مين_برينت_بوردير": "fancy_text.main.print_border",
    "فانسي_نص_مين_برينت_سباركليس": "fancy_text.main.print_sparkles",
    "فانسي_نص_مين_برينت_سمال_فانسي_نص": "fancy_text.main.print_small_fancy_text",
    "فانسي_نص_مين_برينت_سينتيريد": "fancy_text.main.print_centered",
    "فانسي_نص_مين_برينت_فانسي_نص": "fancy_text.main.print_fancy_text",
    "فانسي_نص_مين_تيرمينال_حجم": "fancy_text.main.terminal_size",
    "فانسي_نص_مين_جرادينت_نص": "fancy_text.main.gradient_text",
    "فانسي_نص_مين_جينيرات_اسي_ارت": "fancy_text.main.generate_ascii_art",
    "فانسي_نص_مين_جينيرات_سمال_اسي_ارت": "fancy_text.main.generate_small_ascii_art",
    "فانسي_نص_مين_ديسبلي_نص": "fancy_text.main.display_text",
    "فانسي_نص_مين_رينبو_كولور": "fancy_text.main.rainbow_color",
    "فانسي_نص_مين_مين": "fancy_text.main.main",
}

YOU_ARE_GAY_CONSTS = {
}

IMPORT_MODULES = ['fancy_text', 'fancy_text.main']
IMPORT_CHECK = r"(?<![\w.])(?:fancy_text)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YOU_ARE_GAY_HELP = [
    "# you_are_gay - مكتبة fancy_text للغة APL",
]

_YOU_ARE_GAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _you_are_gay_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YOU_ARE_GAY_CONSTS:
        return YOU_ARE_GAY_CONSTS[word]
    if word in YOU_ARE_GAY_FUNCS:
        return YOU_ARE_GAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YOU_ARE_GAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YOU_ARE_GAY_TOKEN.sub(_you_are_gay_replace, text)
