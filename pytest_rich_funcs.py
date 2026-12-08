"""مولّد تلقائياً — مكتبة pytest_rich لـ APL.

مكتبة pytest_rich للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_rich، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RICH_FUNCS = {
    "بيتيست_ريتش_بلوجين_بيتيست_ادوبتيون": "pytest_rich.plugin.pytest_addoption",
    "بيتيست_ريتش_بلوجين_بيتيست_كونفيجور": "pytest_rich.plugin.pytest_configure",
    "بيتيست_ريتش_تراسيباك_ريتش_استثناء_سلسلة_ريبر": "pytest_rich.traceback.RichExceptionChainRepr",
    "بيتيست_ريتش_تراسيباك_ريتش_استثناء_سلسلة_ريبر_جلب_ثيم": "pytest_rich.traceback.RichExceptionChainRepr.get_theme",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير": "pytest_rich.terminal.RichTerminalReporter",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_برينت_سوماري": "pytest_rich.terminal.RichTerminalReporter.print_summary",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_بلوجين_ريجيستيريد": "pytest_rich.terminal.RichTerminalReporter.pytest_plugin_registered",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_ديسيليكتيد": "pytest_rich.terminal.RichTerminalReporter.pytest_deselected",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_رونتيست_لوجريبورت": "pytest_rich.terminal.RichTerminalReporter.pytest_runtest_logreport",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_رونتيست_لوجستارت": "pytest_rich.terminal.RichTerminalReporter.pytest_runtest_logstart",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_رونتيست_لوجفينيش": "pytest_rich.terminal.RichTerminalReporter.pytest_runtest_logfinish",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_سيسيونستارت": "pytest_rich.terminal.RichTerminalReporter.pytest_sessionstart",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_سيسيونفينيش": "pytest_rich.terminal.RichTerminalReporter.pytest_sessionfinish",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_كوليكتريبورت": "pytest_rich.terminal.RichTerminalReporter.pytest_collectreport",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_كوليكتيون": "pytest_rich.terminal.RichTerminalReporter.pytest_collection",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_كوليكتيون_فينيش": "pytest_rich.terminal.RichTerminalReporter.pytest_collection_finish",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_كيبورد_ينتيروبت": "pytest_rich.terminal.RichTerminalReporter.pytest_keyboard_interrupt",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_وارنينج_ريكورديد": "pytest_rich.terminal.RichTerminalReporter.pytest_warning_recorded",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_ونكونفيجور": "pytest_rich.terminal.RichTerminalReporter.pytest_unconfigure",
    "بيتيست_ريتش_تيرمينال_ريتش_تيرمينال_ريبورتير_بيتيست_ينتيرناليرور": "pytest_rich.terminal.RichTerminalReporter.pytest_internalerror",
    "بيتيست_ريتش_كابتور_ساف_تيرمينال_اوتبوت": "pytest_rich.capture.save_terminal_output",
    "بيتيست_ريتش_هيدير_جينيرات_هيدير_بانيل": "pytest_rich.header.generate_header_panel",
}

PYTEST_RICH_CONSTS = {
}

IMPORT_MODULES = ['pytest_rich', 'pytest_rich.capture', 'pytest_rich.header', 'pytest_rich.plugin', 'pytest_rich.terminal', 'pytest_rich.traceback']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_rich)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RICH_HELP = [
    "# pytest_rich - مكتبة pytest_rich للغة APL",
]

_PYTEST_RICH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_rich_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RICH_CONSTS:
        return PYTEST_RICH_CONSTS[word]
    if word in PYTEST_RICH_FUNCS:
        return PYTEST_RICH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RICH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RICH_TOKEN.sub(_pytest_rich_replace, text)
