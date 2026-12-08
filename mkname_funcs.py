"""مولّد تلقائياً — مكتبة mkname لـ APL.

مكتبة mkname للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkname، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKNAME_FUNCS = {
    "مكنام_تولس_أضف": "mkname.tools.add",
    "مكنام_تولس_اقرأ_اسم_سينسوس": "mkname.tools.read_name_census",
    "مكنام_تولس_اقرأ_كسف": "mkname.tools.read_csv",
    "مكنام_تولس_اقرأ_وس_سينسوس": "mkname.tools.read_us_census",
    "مكنام_تولس_اكتب_اس_كسف": "mkname.tools.write_as_csv",
    "مكنام_تولس_انسخ": "mkname.tools.copy",
    "مكنام_تولس_جديد": "mkname.tools.new",
    "مكنام_تولس_رينديكس": "mkname.tools.reindex",
    "مكنام_تولس_يكسبورت": "mkname.tools.export",
    "مكنام_تولس_يمبورت": "mkname.tools.import_",
    "مكنام_دب_أضف_اسم_إلى_دب": "mkname.db.add_name_to_db",
    "مكنام_دب_أضف_ناميس_إلى_دب": "mkname.db.add_names_to_db",
    "مكنام_دب_إنشاء_يمبتي_دب": "mkname.db.create_empty_db",
    "مكنام_دب_بروتيكتس_كونيكتيون": "mkname.db.protects_connection",
    "مكنام_دب_جلب_أقصى_يد": "mkname.db.get_max_id",
    "مكنام_دب_جلب_جينديرس": "mkname.db.get_genders",
    "مكنام_دب_جلب_داتيس": "mkname.db.get_dates",
    "مكنام_دب_جلب_ساورسيس": "mkname.db.get_sources",
    "مكنام_دب_جلب_كولتوريس": "mkname.db.get_cultures",
    "مكنام_دب_جلب_كيندس": "mkname.db.get_kinds",
    "مكنام_دب_جلب_ناميس": "mkname.db.get_names",
    "مكنام_دب_جلب_ناميس_حسب_كيند": "mkname.db.get_names_by_kind",
    "مكنام_دب_دوبليكات_دب": "mkname.db.duplicate_db",
    "مكنام_دب_ديسكونيكت_دب": "mkname.db.disconnect_db",
    "مكنام_دب_كونيكت_دب": "mkname.db.connect_db",
    "مكنام_دب_ماكيس_كونيكتيون": "mkname.db.makes_connection",
    "مكنام_كلي_أضف_إعداد_ارجس": "mkname.cli.add_config_args",
    "مكنام_كلي_أضف_بوستبروسيسينج_ارجس": "mkname.cli.add_postprocessing_args",
    "مكنام_كلي_أضف_صفّي_ارجس": "mkname.cli.add_filter_args",
    "مكنام_كلي_اكتب_اوتبوت": "mkname.cli.write_output",
    "مكنام_كلي_بارس_أضف": "mkname.cli.parse_add",
    "مكنام_كلي_بارس_انسخ": "mkname.cli.parse_copy",
    "مكنام_كلي_بارس_بيك": "mkname.cli.parse_pick",
    "مكنام_كلي_بارس_جديد": "mkname.cli.parse_new",
    "مكنام_كلي_بارس_سيلابل": "mkname.cli.parse_syllable",
    "مكنام_كلي_بارس_قائمة": "mkname.cli.parse_list",
    "مكنام_كلي_بارس_كلي": "mkname.cli.parse_cli",
    "مكنام_كلي_بارس_كومباوند": "mkname.cli.parse_compound",
    "مكنام_كلي_بارس_مكنام_تولس": "mkname.cli.parse_mkname_tools",
    "مكنام_كلي_بارس_يكسبورت": "mkname.cli.parse_export",
    "مكنام_كلي_بارس_يمبورت": "mkname.cli.parse_import",
    "مكنام_كلي_سوبارسير": "mkname.cli.subparser",
    "مكنام_كلي_نمط_أضف": "mkname.cli.mode_add",
    "مكنام_كلي_نمط_انسخ": "mkname.cli.mode_copy",
    "مكنام_كلي_نمط_بيك": "mkname.cli.mode_pick",
    "مكنام_كلي_نمط_جديد": "mkname.cli.mode_new",
    "مكنام_كلي_نمط_سيلابل": "mkname.cli.mode_syllable",
    "مكنام_كلي_نمط_قائمة": "mkname.cli.mode_list",
    "مكنام_كلي_نمط_كومباوند": "mkname.cli.mode_compound",
    "مكنام_كلي_نمط_يكسبورت": "mkname.cli.mode_export",
    "مكنام_كلي_نمط_يمبورت": "mkname.cli.mode_import",
    "مكنام_مكنام_إنشاء_سيلابل_اسم": "mkname.mkname.create_syllable_name",
    "مكنام_مكنام_إنشاء_كومباوند_اسم": "mkname.mkname.create_compound_name",
    "مكنام_مكنام_بويلد_سيلابل_اسم_فروم_ناميس": "mkname.mkname.build_syllable_name_from_names",
    "مكنام_مكنام_بويلد_فروم_سيلابليس": "mkname.mkname.build_from_syllables",
    "مكنام_مكنام_بويلد_كومباوند_اسم": "mkname.mkname.build_compound_name",
    "مكنام_مكنام_بويلد_كومباوند_اسم_فروم_ناميس": "mkname.mkname.build_compound_name_from_names",
    "مكنام_مكنام_بيك_اسم": "mkname.mkname.pick_name",
    "مكنام_مكنام_سيليكت_اسم": "mkname.mkname.select_name",
    "مكنام_مكنام_سيليكت_اسم_فروم_ناميس": "mkname.mkname.select_name_from_names",
    "مكنام_مكنام_قائمة_ناميس": "mkname.mkname.list_names",
    "مكنام_مكنام_كونفيجور": "mkname.mkname.configure",
    "مكنام_مكنام_موديفي": "mkname.mkname.modify",
    "مكنام_مود_أضف_بونكتواتيون": "mkname.mod.add_punctuation",
    "مكنام_مود_أضف_ليتيرس": "mkname.mod.add_letters",
    "مكنام_مود_ترانسلات_تشاراكتيرس": "mkname.mod.translate_characters",
    "مكنام_مود_جاربل": "mkname.mod.garble",
    "مكنام_مود_داوبل_فويل": "mkname.mod.double_vowel",
    "مكنام_مود_داوبل_ليتير": "mkname.mod.double_letter",
    "مكنام_مود_سيمبل_مود": "mkname.mod.simple_mod",
    "مكنام_مود_فولكانيز": "mkname.mod.vulcanize",
    "مكنام_مود_كومباوند_ناميس": "mkname.mod.compound_names",
    "مكنام_مود_ماك_سيفي": "mkname.mod.make_scifi",
    "مكنام_موديل_اسم": "mkname.model.Name",
    "مكنام_موديل_اسم_استوبل": "mkname.model.Name.astuple",
    "مكنام_موديل_اسم_اسديكت": "mkname.model.Name.asdict",
    "مكنام_موديل_اسم_فروم_اسم_سينسوس": "mkname.model.Name.from_name_census",
    "مكنام_موديل_هل_صحيح": "mkname.model.IsInt",
    "مكنام_موديل_هل_نص": "mkname.model.IsStr",
    "مكنام_وتيليتي_رول": "mkname.utility.roll",
    "مكنام_وتيليتي_ريكابيتاليز": "mkname.utility.recapitalize",
    "مكنام_وتيليتي_قسّم_ينتو_سيلابليس": "mkname.utility.split_into_syllables",
    "مكنام_وتيليتي_كالك_كف_باتيرن": "mkname.utility.calc_cv_pattern",
    "مكنام_يكسيبتيونس_ID_كوليسيون_خطأ": "mkname.exceptions.IDCollisionError",
    "مكنام_يكسيبتيونس_إعداد_ملف_دويس_نوت_يكسيست_خطأ": "mkname.exceptions.ConfigFileDoesNotExistError",
    "مكنام_يكسيبتيونس_افتراضي_داتاباس_اكتب_خطأ": "mkname.exceptions.DefaultDatabaseWriteError",
    "مكنام_يكسيبتيونس_مسار_دويس_نوت_يكسيست_خطأ": "mkname.exceptions.PathDoesNotExistError",
    "مكنام_يكسيبتيونس_مسار_يكسيستس_خطأ": "mkname.exceptions.PathExistsError",
    "مكنام_يكسيبتيونس_نص_يكسيدس_وبير_باوند": "mkname.exceptions.StrExceedsUpperBound",
    "مكنام_يكسيبتيونس_نوت_A_داتاباس_خطأ": "mkname.exceptions.NotADatabaseError",
    "مكنام_يكسيبتيونس_ونسوبورتيد_بيثون_فيرسيون_خطأ": "mkname.exceptions.UnsupportedPythonVersionError",
    "مكنام_يكسيبتيونس_ينفاليد_يمبورت_فورمات_خطأ": "mkname.exceptions.InvalidImportFormatError",
    "مكنام_ينيت_اقرأ_إعداد": "mkname.init.read_config",
    "مكنام_ينيت_اقرأ_تومل": "mkname.init.read_toml",
    "مكنام_ينيت_اكتب_إعداد_ملف": "mkname.init.write_config_file",
    "مكنام_ينيت_بويلد_سيرتش_باثس": "mkname.init.build_search_paths",
    "مكنام_ينيت_جلب_إعداد": "mkname.init.get_config",
    "مكنام_ينيت_جلب_افتراضي_إعداد": "mkname.init.get_default_config",
    "مكنام_ينيت_جلب_افتراضي_دب": "mkname.init.get_default_db",
    "مكنام_ينيت_جلب_افتراضي_مسار": "mkname.init.get_default_path",
    "مكنام_ينيت_جلب_دب": "mkname.init.get_db",
    "مكنام_ينيت_جلب_نص": "mkname.init.get_text",
}

MKNAME_CONSTS = {
    "مكنام_كونستانتس_SCIFI_ليتيرس": "mkname.constants.SCIFI_LETTERS",
    "مكنام_كونستانتس_بونكتواتيون": "mkname.constants.PUNCTUATION",
    "مكنام_كونستانتس_فويلس": "mkname.constants.VOWELS",
    "مكنام_كونستانتس_كونسونانتس": "mkname.constants.CONSONANTS",
    "مكنام_مكنام_SCIFI_ليتيرس": "mkname.mkname.SCIFI_LETTERS",
    "مكنام_مكنام_بونكتواتيون": "mkname.mkname.PUNCTUATION",
    "مكنام_مكنام_فويلس": "mkname.mkname.VOWELS",
    "مكنام_مكنام_كونسونانتس": "mkname.mkname.CONSONANTS",
    "مكنام_مود_SCIFI_ليتيرس": "mkname.mod.SCIFI_LETTERS",
    "مكنام_مود_بونكتواتيون": "mkname.mod.PUNCTUATION",
    "مكنام_مود_فويلس": "mkname.mod.VOWELS",
    "مكنام_مود_كونسونانتس": "mkname.mod.CONSONANTS",
    "مكنام_وتيليتي_فويلس": "mkname.utility.VOWELS",
    "مكنام_وتيليتي_كونسونانتس": "mkname.utility.CONSONANTS",
    "مكنام_ينيت_DB_NAME": "mkname.init.DB_NAME",
    "مكنام_ينيت_ديفاولتس_CONF_NAME": "mkname.init.DEFAULTS_CONF_NAME",
}

IMPORT_MODULES = ['mkname', 'mkname.cli', 'mkname.constants', 'mkname.db', 'mkname.exceptions', 'mkname.init', 'mkname.mkname', 'mkname.mod', 'mkname.model', 'mkname.tools', 'mkname.utility']
IMPORT_CHECK = r"(?<![\w.])(?:mkname)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKNAME_HELP = [
    "# mkname - مكتبة mkname للغة APL",
]

_MKNAME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkname_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKNAME_CONSTS:
        return MKNAME_CONSTS[word]
    if word in MKNAME_FUNCS:
        return MKNAME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKNAME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKNAME_TOKEN.sub(_mkname_replace, text)
