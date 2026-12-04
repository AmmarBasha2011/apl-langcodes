"""مولّد تلقائياً — مكتبة langcodes لـ APL.

مكتبة langcodes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langcodes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCODES_FUNCS = {
    "لانجكوديس_بويلد_بيانات_اقرأ_فاليديتي_ريجيكس": "langcodes.build_data.read_validity_regex",
    "لانجكوديس_بويلد_بيانات_اقرأ_كلدر_سوبليمينتال": "langcodes.build_data.read_cldr_supplemental",
    "لانجكوديس_بويلد_بيانات_اقرأ_لانجواج_ديستانسيس": "langcodes.build_data.read_language_distances",
    "لانجكوديس_بويلد_بيانات_اقرأ_يانا_ريجيستري_ريبلاسيمينتس": "langcodes.build_data.read_iana_registry_replacements",
    "لانجكوديس_بويلد_بيانات_اقرأ_يانا_ريجيستري_سكريبتس": "langcodes.build_data.read_iana_registry_scripts",
    "لانجكوديس_بويلد_بيانات_اقرأ_يانا_ريجيستري_سوبريس_سكريبتس": "langcodes.build_data.read_iana_registry_suppress_scripts",
    "لانجكوديس_بويلد_بيانات_اقرأ_يانا_ريجيستري_ماكرولانجواجيس": "langcodes.build_data.read_iana_registry_macrolanguages",
    "لانجكوديس_بويلد_بيانات_اكتب_بيثون_ضبط": "langcodes.build_data.write_python_set",
    "لانجكوديس_بويلد_بيانات_اكتب_بيثون_قاموس": "langcodes.build_data.write_python_dict",
    "لانجكوديس_بويلد_بيانات_بويلد_بيانات": "langcodes.build_data.build_data",
    "لانجكوديس_بيست_طابق": "langcodes.best_match",
    "لانجكوديس_تاج_بارسير_بارس_تاج": "langcodes.tag_parser.parse_tag",
    "لانجكوديس_تاج_بارسير_بارس_سوبتاجس": "langcodes.tag_parser.parse_subtags",
    "لانجكوديس_تاج_بارسير_بارس_يكستلانج": "langcodes.tag_parser.parse_extlang",
    "لانجكوديس_تاج_بارسير_بارس_يكستينسيون": "langcodes.tag_parser.parse_extension",
    "لانجكوديس_تاج_بارسير_سوبتاج_خطأ": "langcodes.tag_parser.subtag_error",
    "لانجكوديس_تاج_بارسير_لانجواج_تاج_خطأ": "langcodes.tag_parser.LanguageTagError",
    "لانجكوديس_تاج_بارسير_نورماليز_تشاراكتيرس": "langcodes.tag_parser.normalize_characters",
    "لانجكوديس_تاج_بارسير_وردير_خطأ": "langcodes.tag_parser.order_error",
    "لانجكوديس_تاج_ديستانك": "langcodes.tag_distance",
    "لانجكوديس_تاج_طابق_سكور": "langcodes.tag_match_score",
    "لانجكوديس_تاج_هل_فاليد": "langcodes.tag_is_valid",
    "لانجكوديس_ريجيستري_بارسير_بارس_ريجيستري": "langcodes.registry_parser.parse_registry",
    "لانجكوديس_ريجيستري_بارسير_بارس_عنصر": "langcodes.registry_parser.parse_item",
    "لانجكوديس_ريجيستري_بارسير_بارس_ملف": "langcodes.registry_parser.parse_file",
    "لانجكوديس_ستاندارديز_تاج": "langcodes.standardize_tag",
    "لانجكوديس_كلوسيست_سوبورتيد_طابق": "langcodes.closest_supported_match",
    "لانجكوديس_كلوسيست_طابق": "langcodes.closest_match",
    "لانجكوديس_لانجواج": "langcodes.Language",
    "لانجكوديس_لانجواج_إلى_الفا_3": "langcodes.Language.to_alpha3",
    "لانجكوديس_لانجواج_إلى_تاج": "langcodes.Language.to_tag",
    "لانجكوديس_لانجواج_إلى_قاموس": "langcodes.Language.to_dict",
    "لانجكوديس_لانجواج_اسوم_سكريبت": "langcodes.Language.assume_script",
    "لانجكوديس_لانجواج_اوتونيم": "langcodes.Language.autonym",
    "لانجكوديس_لانجواج_برودير_تاجس": "langcodes.Language.broader_tags",
    "لانجكوديس_لانجواج_برودين": "langcodes.Language.broaden",
    "لانجكوديس_لانجواج_بريفير_ماكرولانجواج": "langcodes.Language.prefer_macrolanguage",
    "لانجكوديس_لانجواج_تيريتوري_اسم": "langcodes.Language.territory_name",
    "لانجكوديس_لانجواج_جد": "langcodes.Language.find",
    "لانجكوديس_لانجواج_جد_اسم": "langcodes.Language.find_name",
    "لانجكوديس_لانجواج_جلب": "langcodes.Language.get",
    "لانجكوديس_لانجواج_حدّث": "langcodes.Language.update",
    "لانجكوديس_لانجواج_حدّث_قاموس": "langcodes.Language.update_dict",
    "لانجكوديس_لانجواج_ديسبلي_اسم": "langcodes.Language.display_name",
    "لانجكوديس_لانجواج_ديستانك": "langcodes.Language.distance",
    "لانجكوديس_لانجواج_ديستانك_صف_ديستانك_مخزّن": "langcodes.language_distance.tuple_distance_cached",
    "لانجكوديس_لانجواج_ديسكريب": "langcodes.Language.describe",
    "لانجكوديس_لانجواج_ريجيون_اسم": "langcodes.Language.region_name",
    "لانجكوديس_لانجواج_سبيكينج_بوبولاتيون": "langcodes.Language.speaking_population",
    "لانجكوديس_لانجواج_سكريبت_اسم": "langcodes.Language.script_name",
    "لانجكوديس_لانجواج_سيمبليفي_سكريبت": "langcodes.Language.simplify_script",
    "لانجكوديس_لانجواج_طابق_سكور": "langcodes.Language.match_score",
    "لانجكوديس_لانجواج_فاريانت_ناميس": "langcodes.Language.variant_names",
    "لانجكوديس_لانجواج_فيل_ليكيلي_قيم": "langcodes.Language.fill_likely_values",
    "لانجكوديس_لانجواج_لانجواج_اسم": "langcodes.Language.language_name",
    "لانجكوديس_لانجواج_ماك": "langcodes.Language.make",
    "لانجكوديس_لانجواج_ماكسيميز": "langcodes.Language.maximize",
    "لانجكوديس_لانجواج_هل_فاليد": "langcodes.Language.is_valid",
    "لانجكوديس_لانجواج_وريتينج_بوبولاتيون": "langcodes.Language.writing_population",
    "لانجكوديس_لانجواج_يملك_اسم_بيانات": "langcodes.Language.has_name_data",
    "لانجكوديس_وتيل_بيانات_فيلينام": "langcodes.util.data_filename",
}

LANGCODES_CONSTS = {
    "لانجكوديس_افتراضي_لانجواج": "langcodes.DEFAULT_LANGUAGE",
    "لانجكوديس_بويلد_بيانات_جينيراتيد_هيدير": "langcodes.build_data.GENERATED_HEADER",
    "لانجكوديس_تاج_بارسير_تيريتوري": "langcodes.tag_parser.TERRITORY",
    "لانجكوديس_تاج_بارسير_سكريبت": "langcodes.tag_parser.SCRIPT",
    "لانجكوديس_تاج_بارسير_فاريانت": "langcodes.tag_parser.VARIANT",
    "لانجكوديس_تاج_بارسير_يكستلانج": "langcodes.tag_parser.EXTLANG",
    "لانجكوديس_تاج_بارسير_يكستينسيون": "langcodes.tag_parser.EXTENSION",
    "لانجكوديس_لانجواج_NAME_يمبورت_ميساج": "langcodes.LANGUAGE_NAME_IMPORT_MESSAGE",
    "لانجكوديس_لانجواج_ديستانك_افتراضي_تيريتوري_ديستانك": "langcodes.language_distance.DEFAULT_TERRITORY_DISTANCE",
    "لانجكوديس_لانجواج_ديستانك_افتراضي_سكريبت_ديستانك": "langcodes.language_distance.DEFAULT_SCRIPT_DISTANCE",
    "لانجكوديس_لانجواج_ديستانك_افتراضي_لانجواج_ديستانك": "langcodes.language_distance.DEFAULT_LANGUAGE_DISTANCE",
}

IMPORT_MODULES = ['langcodes', 'langcodes.build_data', 'langcodes.language_distance', 'langcodes.registry_parser', 'langcodes.tag_parser', 'langcodes.util']
IMPORT_CHECK = r"(?<![\w.])(?:langcodes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCODES_HELP = [
    "# langcodes - مكتبة langcodes للغة APL",
]

_LANGCODES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langcodes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCODES_CONSTS:
        return LANGCODES_CONSTS[word]
    if word in LANGCODES_FUNCS:
        return LANGCODES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCODES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCODES_TOKEN.sub(_langcodes_replace, text)
