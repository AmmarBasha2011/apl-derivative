"""مولّد تلقائياً — مكتبة derivative لـ APL.

مكتبة derivative للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية derivative، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DERIVATIVE_FUNCS = {
    "ديريفاتيف_دجلوبال_تريند_فيلتيريد": "derivative.dglobal.TrendFiltered",
    "ديريفاتيف_دجلوبال_تريند_فيلتيريد_كومبوت": "derivative.dglobal.TrendFiltered.compute",
    "ديريفاتيف_دجلوبال_تريند_فيلتيريد_كومبوت_فور": "derivative.dglobal.TrendFiltered.compute_for",
    "ديريفاتيف_دجلوبال_تريند_فيلتيريد_كومبوت_كس": "derivative.dglobal.TrendFiltered.compute_x",
    "ديريفاتيف_دجلوبال_تريند_فيلتيريد_كومبوت_كس_فور": "derivative.dglobal.TrendFiltered.compute_x_for",
    "ديريفاتيف_دجلوبال_سبلين": "derivative.dglobal.Spline",
    "ديريفاتيف_دجلوبال_سبلين_كومبوت": "derivative.dglobal.Spline.compute",
    "ديريفاتيف_دجلوبال_سبلين_كومبوت_فور": "derivative.dglobal.Spline.compute_for",
    "ديريفاتيف_دجلوبال_سبيكترال": "derivative.dglobal.Spectral",
    "ديريفاتيف_دجلوبال_سبيكترال_كومبوت": "derivative.dglobal.Spectral.compute",
    "ديريفاتيف_دجلوبال_سبيكترال_كومبوت_فور": "derivative.dglobal.Spectral.compute_for",
    "ديريفاتيف_دجلوبال_كالمان": "derivative.dglobal.Kalman",
    "ديريفاتيف_دجلوبال_كالمان_كومبوت": "derivative.dglobal.Kalman.compute",
    "ديريفاتيف_دجلوبال_كالمان_كومبوت_فور": "derivative.dglobal.Kalman.compute_for",
    "ديريفاتيف_دجلوبال_كالمان_كومبوت_كس": "derivative.dglobal.Kalman.compute_x",
    "ديريفاتيف_دجلوبال_كالمان_كومبوت_كس_فور": "derivative.dglobal.Kalman.compute_x_for",
    "ديريفاتيف_دجلوبال_كيرنيل": "derivative.dglobal.Kernel",
    "ديريفاتيف_دجلوبال_كيرنيل_كومبوت": "derivative.dglobal.Kernel.compute",
    "ديريفاتيف_دجلوبال_كيرنيل_كومبوت_فور": "derivative.dglobal.Kernel.compute_for",
    "ديريفاتيف_دجلوبال_كيرنيل_كومبوت_كس": "derivative.dglobal.Kernel.compute_x",
    "ديريفاتيف_دجلوبال_كيرنيل_كومبوت_كس_فور": "derivative.dglobal.Kernel.compute_x_for",
    "ديريفاتيف_دلوكال_سافيتزكي_جولي": "derivative.dlocal.SavitzkyGolay",
    "ديريفاتيف_دلوكال_سافيتزكي_جولي_كومبوت": "derivative.dlocal.SavitzkyGolay.compute",
    "ديريفاتيف_دلوكال_فينيت_فرق": "derivative.dlocal.FiniteDifference",
    "ديريفاتيف_دلوكال_فينيت_فرق_كومبوت": "derivative.dlocal.FiniteDifference.compute",
    "ديريفاتيف_ديفيرينتياتيون_دكسدت": "derivative.differentiation.dxdt",
    "ديريفاتيف_ديفيرينتياتيون_ديريفاتيف": "derivative.differentiation.Derivative",
    "ديريفاتيف_ديفيرينتياتيون_ديريفاتيف_د": "derivative.differentiation.Derivative.d",
    "ديريفاتيف_ديفيرينتياتيون_ديريفاتيف_كس": "derivative.differentiation.Derivative.x",
    "ديريفاتيف_ديفيرينتياتيون_ديريفاتيف_كومبوت": "derivative.differentiation.Derivative.compute",
    "ديريفاتيف_ديفيرينتياتيون_ديريفاتيف_كومبوت_فور": "derivative.differentiation.Derivative.compute_for",
    "ديريفاتيف_ديفيرينتياتيون_ديريفاتيف_كومبوت_كس": "derivative.differentiation.Derivative.compute_x",
    "ديريفاتيف_ديفيرينتياتيون_ديريفاتيف_كومبوت_كس_فور": "derivative.differentiation.Derivative.compute_x_for",
    "ديريفاتيف_ديفيرينتياتيون_ريجيستير": "derivative.differentiation.register",
    "ديريفاتيف_ديفيرينتياتيون_سموث_كس": "derivative.differentiation.smooth_x",
    "ديريفاتيف_وتيلس_ديريف": "derivative.utils.deriv",
    "ديريفاتيف_وتيلس_ينتيج": "derivative.utils.integ",
}

DERIVATIVE_CONSTS = {
}

IMPORT_MODULES = ['derivative', 'derivative.dglobal', 'derivative.differentiation', 'derivative.dlocal', 'derivative.utils']
IMPORT_CHECK = r"(?<![\w.])(?:derivative)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DERIVATIVE_HELP = [
    "# derivative - مكتبة derivative للغة APL",
]

_DERIVATIVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _derivative_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DERIVATIVE_CONSTS:
        return DERIVATIVE_CONSTS[word]
    if word in DERIVATIVE_FUNCS:
        return DERIVATIVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DERIVATIVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DERIVATIVE_TOKEN.sub(_derivative_replace, text)
