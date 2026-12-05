"""مولّد تلقائياً — مكتبة sqlalchemy_filters لـ APL.

مكتبة sqlalchemy_filters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_filters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_FILTERS_FUNCS = {
    "سقلالتشيمي_فيلتيرس_باجيناتيون_ابلي_باجيناتيون": "sqlalchemy_filters.pagination.apply_pagination",
    "سقلالتشيمي_فيلتيرس_سورتينج_ابلي_رتّب": "sqlalchemy_filters.sorting.apply_sort",
    "سقلالتشيمي_فيلتيرس_سورتينج_جلب_ناميد_موديلس": "sqlalchemy_filters.sorting.get_named_models",
    "سقلالتشيمي_فيلتيرس_سورتينج_رتّب": "sqlalchemy_filters.sorting.Sort",
    "سقلالتشيمي_فيلتيرس_سورتينج_رتّب_جلب_ناميد_موديلس": "sqlalchemy_filters.sorting.Sort.get_named_models",
    "سقلالتشيمي_فيلتيرس_سورتينج_رتّب_فورمات_فور_سقلالتشيمي": "sqlalchemy_filters.sorting.Sort.format_for_sqlalchemy",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_ابلي_فيلتيرس": "sqlalchemy_filters.filters.apply_filters",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_بولين_صفّي": "sqlalchemy_filters.filters.BooleanFilter",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_بولين_صفّي_جلب_ناميد_موديلس": "sqlalchemy_filters.filters.BooleanFilter.get_named_models",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_بولين_صفّي_فورمات_فور_سقلالتشيمي": "sqlalchemy_filters.filters.BooleanFilter.format_for_sqlalchemy",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_بولين_فونكتيون": "sqlalchemy_filters.filters.BooleanFunction",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_بويلد_فيلتيرس": "sqlalchemy_filters.filters.build_filters",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_جلب_ناميد_موديلس": "sqlalchemy_filters.filters.get_named_models",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_صفّي": "sqlalchemy_filters.filters.Filter",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_صفّي_جلب_ناميد_موديلس": "sqlalchemy_filters.filters.Filter.get_named_models",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_صفّي_فورمات_فور_سقلالتشيمي": "sqlalchemy_filters.filters.Filter.format_for_sqlalchemy",
    "سقلالتشيمي_فيلتيرس_فيلتيرس_وبيراتور": "sqlalchemy_filters.filters.Operator",
    "سقلالتشيمي_فيلتيرس_لودس_ابلي_لودس": "sqlalchemy_filters.loads.apply_loads",
    "سقلالتشيمي_فيلتيرس_لودس_جلب_ناميد_موديلس": "sqlalchemy_filters.loads.get_named_models",
    "سقلالتشيمي_فيلتيرس_لودس_حمّل_فقط": "sqlalchemy_filters.loads.LoadOnly",
    "سقلالتشيمي_فيلتيرس_لودس_حمّل_فقط_جلب_ناميد_موديلس": "sqlalchemy_filters.loads.LoadOnly.get_named_models",
    "سقلالتشيمي_فيلتيرس_لودس_حمّل_فقط_فورمات_فور_سقلالتشيمي": "sqlalchemy_filters.loads.LoadOnly.format_for_sqlalchemy",
    "سقلالتشيمي_فيلتيرس_موديلس_اوتو_اربط": "sqlalchemy_filters.models.auto_join",
    "سقلالتشيمي_فيلتيرس_موديلس_جلب_افتراضي_موديل": "sqlalchemy_filters.models.get_default_model",
    "سقلالتشيمي_فيلتيرس_موديلس_جلب_كويري_موديلس": "sqlalchemy_filters.models.get_query_models",
    "سقلالتشيمي_فيلتيرس_موديلس_جلب_موديل_فروم_تابل": "sqlalchemy_filters.models.get_model_from_table",
    "سقلالتشيمي_فيلتيرس_موديلس_جلب_موديل_فروم_سبيك": "sqlalchemy_filters.models.get_model_from_spec",
    "سقلالتشيمي_فيلتيرس_موديلس_جلب_موديل_كلاس_حسب_اسم": "sqlalchemy_filters.models.get_model_class_by_name",
    "سقلالتشيمي_فيلتيرس_موديلس_سقلالتشيمي_فيرسيون_لت": "sqlalchemy_filters.models.sqlalchemy_version_lt",
    "سقلالتشيمي_فيلتيرس_موديلس_فيلد": "sqlalchemy_filters.models.Field",
    "سقلالتشيمي_فيلتيرس_موديلس_فيلد_جلب_سقلالتشيمي_فيلد": "sqlalchemy_filters.models.Field.get_sqlalchemy_field",
    "سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_حمّل_فورمات": "sqlalchemy_filters.exceptions.BadLoadFormat",
    "سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_رتّب_فورمات": "sqlalchemy_filters.exceptions.BadSortFormat",
    "سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_سبيك": "sqlalchemy_filters.exceptions.BadSpec",
    "سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_صفّي_فورمات": "sqlalchemy_filters.exceptions.BadFilterFormat",
    "سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_كويري": "sqlalchemy_filters.exceptions.BadQuery",
    "سقلالتشيمي_فيلتيرس_يكسيبتيونس_فيلد_نوت_فاوند": "sqlalchemy_filters.exceptions.FieldNotFound",
    "سقلالتشيمي_فيلتيرس_يكسيبتيونس_ينفاليد_باج": "sqlalchemy_filters.exceptions.InvalidPage",
}

SQLALCHEMY_FILTERS_CONSTS = {
    "سقلالتشيمي_فيلتيرس_سورتينج_SORT_اسيندينج": "sqlalchemy_filters.sorting.SORT_ASCENDING",
    "سقلالتشيمي_فيلتيرس_سورتينج_SORT_ديسيندينج": "sqlalchemy_filters.sorting.SORT_DESCENDING",
}

IMPORT_MODULES = ['sqlalchemy_filters', 'sqlalchemy_filters.exceptions', 'sqlalchemy_filters.filters', 'sqlalchemy_filters.loads', 'sqlalchemy_filters.models', 'sqlalchemy_filters.pagination', 'sqlalchemy_filters.sorting']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_filters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_FILTERS_HELP = [
    "# sqlalchemy_filters - مكتبة sqlalchemy_filters للغة APL",
]

_SQLALCHEMY_FILTERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_filters_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_FILTERS_CONSTS:
        return SQLALCHEMY_FILTERS_CONSTS[word]
    if word in SQLALCHEMY_FILTERS_FUNCS:
        return SQLALCHEMY_FILTERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_FILTERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_FILTERS_TOKEN.sub(_sqlalchemy_filters_replace, text)
