# مكتبة mkname للغة APL

مكتبة mkname للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mkname`.

## التثبيت

```
عمار مكتبة تحميل mkname
```

أو من داخل مشروعك:

```apl
استورد mkname
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mkname`، فلازم تكون متسطبة:

```
pip install mkname
```

## الكلمات اللي بتضيفها

**118 عنصراً عربياً** (الدوال: 102، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكنام_تولس_أضف` | `mkname.tools.add` | دالة |
| `مكنام_تولس_اقرأ_اسم_سينسوس` | `mkname.tools.read_name_census` | دالة |
| `مكنام_تولس_اقرأ_كسف` | `mkname.tools.read_csv` | دالة |
| `مكنام_تولس_اقرأ_وس_سينسوس` | `mkname.tools.read_us_census` | دالة |
| `مكنام_تولس_اكتب_اس_كسف` | `mkname.tools.write_as_csv` | دالة |
| `مكنام_تولس_انسخ` | `mkname.tools.copy` | دالة |
| `مكنام_تولس_جديد` | `mkname.tools.new` | دالة |
| `مكنام_تولس_رينديكس` | `mkname.tools.reindex` | دالة |
| `مكنام_تولس_يكسبورت` | `mkname.tools.export` | دالة |
| `مكنام_تولس_يمبورت` | `mkname.tools.import_` | دالة |
| `مكنام_دب_أضف_اسم_إلى_دب` | `mkname.db.add_name_to_db` | دالة |
| `مكنام_دب_أضف_ناميس_إلى_دب` | `mkname.db.add_names_to_db` | دالة |
| `مكنام_دب_إنشاء_يمبتي_دب` | `mkname.db.create_empty_db` | دالة |
| `مكنام_دب_بروتيكتس_كونيكتيون` | `mkname.db.protects_connection` | دالة |
| `مكنام_دب_جلب_أقصى_يد` | `mkname.db.get_max_id` | دالة |
| `مكنام_دب_جلب_جينديرس` | `mkname.db.get_genders` | دالة |
| `مكنام_دب_جلب_داتيس` | `mkname.db.get_dates` | دالة |
| `مكنام_دب_جلب_ساورسيس` | `mkname.db.get_sources` | دالة |
| `مكنام_دب_جلب_كولتوريس` | `mkname.db.get_cultures` | دالة |
| `مكنام_دب_جلب_كيندس` | `mkname.db.get_kinds` | دالة |
| `مكنام_دب_جلب_ناميس` | `mkname.db.get_names` | دالة |
| `مكنام_دب_جلب_ناميس_حسب_كيند` | `mkname.db.get_names_by_kind` | دالة |
| `مكنام_دب_دوبليكات_دب` | `mkname.db.duplicate_db` | دالة |
| `مكنام_دب_ديسكونيكت_دب` | `mkname.db.disconnect_db` | دالة |
| `مكنام_دب_كونيكت_دب` | `mkname.db.connect_db` | دالة |
| `مكنام_دب_ماكيس_كونيكتيون` | `mkname.db.makes_connection` | دالة |
| `مكنام_كلي_أضف_إعداد_ارجس` | `mkname.cli.add_config_args` | دالة |
| `مكنام_كلي_أضف_بوستبروسيسينج_ارجس` | `mkname.cli.add_postprocessing_args` | دالة |
| `مكنام_كلي_أضف_صفّي_ارجس` | `mkname.cli.add_filter_args` | دالة |
| `مكنام_كلي_اكتب_اوتبوت` | `mkname.cli.write_output` | دالة |
| `مكنام_كلي_بارس_أضف` | `mkname.cli.parse_add` | دالة |
| `مكنام_كلي_بارس_انسخ` | `mkname.cli.parse_copy` | دالة |
| `مكنام_كلي_بارس_بيك` | `mkname.cli.parse_pick` | دالة |
| `مكنام_كلي_بارس_جديد` | `mkname.cli.parse_new` | دالة |
| `مكنام_كلي_بارس_سيلابل` | `mkname.cli.parse_syllable` | دالة |
| `مكنام_كلي_بارس_قائمة` | `mkname.cli.parse_list` | دالة |
| `مكنام_كلي_بارس_كلي` | `mkname.cli.parse_cli` | دالة |
| `مكنام_كلي_بارس_كومباوند` | `mkname.cli.parse_compound` | دالة |
| `مكنام_كلي_بارس_مكنام_تولس` | `mkname.cli.parse_mkname_tools` | دالة |
| `مكنام_كلي_بارس_يكسبورت` | `mkname.cli.parse_export` | دالة |
| `مكنام_كلي_بارس_يمبورت` | `mkname.cli.parse_import` | دالة |
| `مكنام_كلي_سوبارسير` | `mkname.cli.subparser` | دالة |
| `مكنام_كلي_نمط_أضف` | `mkname.cli.mode_add` | دالة |
| `مكنام_كلي_نمط_انسخ` | `mkname.cli.mode_copy` | دالة |
| `مكنام_كلي_نمط_بيك` | `mkname.cli.mode_pick` | دالة |
| `مكنام_كلي_نمط_جديد` | `mkname.cli.mode_new` | دالة |
| `مكنام_كلي_نمط_سيلابل` | `mkname.cli.mode_syllable` | دالة |
| `مكنام_كلي_نمط_قائمة` | `mkname.cli.mode_list` | دالة |
| `مكنام_كلي_نمط_كومباوند` | `mkname.cli.mode_compound` | دالة |
| `مكنام_كلي_نمط_يكسبورت` | `mkname.cli.mode_export` | دالة |
| `مكنام_كلي_نمط_يمبورت` | `mkname.cli.mode_import` | دالة |
| `مكنام_مكنام_إنشاء_سيلابل_اسم` | `mkname.mkname.create_syllable_name` | دالة |
| `مكنام_مكنام_إنشاء_كومباوند_اسم` | `mkname.mkname.create_compound_name` | دالة |
| `مكنام_مكنام_بويلد_سيلابل_اسم_فروم_ناميس` | `mkname.mkname.build_syllable_name_from_names` | دالة |
| `مكنام_مكنام_بويلد_فروم_سيلابليس` | `mkname.mkname.build_from_syllables` | دالة |
| `مكنام_مكنام_بويلد_كومباوند_اسم` | `mkname.mkname.build_compound_name` | دالة |
| `مكنام_مكنام_بويلد_كومباوند_اسم_فروم_ناميس` | `mkname.mkname.build_compound_name_from_names` | دالة |
| `مكنام_مكنام_بيك_اسم` | `mkname.mkname.pick_name` | دالة |
| `مكنام_مكنام_سيليكت_اسم` | `mkname.mkname.select_name` | دالة |
| `مكنام_مكنام_سيليكت_اسم_فروم_ناميس` | `mkname.mkname.select_name_from_names` | دالة |
| `مكنام_مكنام_قائمة_ناميس` | `mkname.mkname.list_names` | دالة |
| `مكنام_مكنام_كونفيجور` | `mkname.mkname.configure` | دالة |
| `مكنام_مكنام_موديفي` | `mkname.mkname.modify` | دالة |
| `مكنام_مود_أضف_بونكتواتيون` | `mkname.mod.add_punctuation` | دالة |
| `مكنام_مود_أضف_ليتيرس` | `mkname.mod.add_letters` | دالة |
| `مكنام_مود_ترانسلات_تشاراكتيرس` | `mkname.mod.translate_characters` | دالة |
| `مكنام_مود_جاربل` | `mkname.mod.garble` | دالة |
| `مكنام_مود_داوبل_فويل` | `mkname.mod.double_vowel` | دالة |
| `مكنام_مود_داوبل_ليتير` | `mkname.mod.double_letter` | دالة |
| `مكنام_مود_سيمبل_مود` | `mkname.mod.simple_mod` | دالة |
| `مكنام_مود_فولكانيز` | `mkname.mod.vulcanize` | دالة |
| `مكنام_مود_كومباوند_ناميس` | `mkname.mod.compound_names` | دالة |
| `مكنام_مود_ماك_سيفي` | `mkname.mod.make_scifi` | دالة |
| `مكنام_موديل_اسم` | `mkname.model.Name` | دالة |
| `مكنام_موديل_اسم_استوبل` | `mkname.model.Name.astuple` | دالة |
| `مكنام_موديل_اسم_اسديكت` | `mkname.model.Name.asdict` | دالة |
| `مكنام_موديل_اسم_فروم_اسم_سينسوس` | `mkname.model.Name.from_name_census` | دالة |
| `مكنام_موديل_هل_صحيح` | `mkname.model.IsInt` | دالة |
| `مكنام_موديل_هل_نص` | `mkname.model.IsStr` | دالة |
| `مكنام_وتيليتي_رول` | `mkname.utility.roll` | دالة |
| `مكنام_وتيليتي_ريكابيتاليز` | `mkname.utility.recapitalize` | دالة |
| `مكنام_وتيليتي_قسّم_ينتو_سيلابليس` | `mkname.utility.split_into_syllables` | دالة |
| `مكنام_وتيليتي_كالك_كف_باتيرن` | `mkname.utility.calc_cv_pattern` | دالة |
| `مكنام_يكسيبتيونس_ID_كوليسيون_خطأ` | `mkname.exceptions.IDCollisionError` | دالة |
| `مكنام_يكسيبتيونس_إعداد_ملف_دويس_نوت_يكسيست_خطأ` | `mkname.exceptions.ConfigFileDoesNotExistError` | دالة |
| `مكنام_يكسيبتيونس_افتراضي_داتاباس_اكتب_خطأ` | `mkname.exceptions.DefaultDatabaseWriteError` | دالة |
| `مكنام_يكسيبتيونس_مسار_دويس_نوت_يكسيست_خطأ` | `mkname.exceptions.PathDoesNotExistError` | دالة |
| `مكنام_يكسيبتيونس_مسار_يكسيستس_خطأ` | `mkname.exceptions.PathExistsError` | دالة |
| `مكنام_يكسيبتيونس_نص_يكسيدس_وبير_باوند` | `mkname.exceptions.StrExceedsUpperBound` | دالة |
| `مكنام_يكسيبتيونس_نوت_A_داتاباس_خطأ` | `mkname.exceptions.NotADatabaseError` | دالة |
| `مكنام_يكسيبتيونس_ونسوبورتيد_بيثون_فيرسيون_خطأ` | `mkname.exceptions.UnsupportedPythonVersionError` | دالة |
| `مكنام_يكسيبتيونس_ينفاليد_يمبورت_فورمات_خطأ` | `mkname.exceptions.InvalidImportFormatError` | دالة |
| `مكنام_ينيت_اقرأ_إعداد` | `mkname.init.read_config` | دالة |
| `مكنام_ينيت_اقرأ_تومل` | `mkname.init.read_toml` | دالة |
| `مكنام_ينيت_اكتب_إعداد_ملف` | `mkname.init.write_config_file` | دالة |
| `مكنام_ينيت_بويلد_سيرتش_باثس` | `mkname.init.build_search_paths` | دالة |
| `مكنام_ينيت_جلب_إعداد` | `mkname.init.get_config` | دالة |
| `مكنام_ينيت_جلب_افتراضي_إعداد` | `mkname.init.get_default_config` | دالة |
| `مكنام_ينيت_جلب_افتراضي_دب` | `mkname.init.get_default_db` | دالة |
| `مكنام_ينيت_جلب_افتراضي_مسار` | `mkname.init.get_default_path` | دالة |
| `مكنام_ينيت_جلب_دب` | `mkname.init.get_db` | دالة |
| `مكنام_ينيت_جلب_نص` | `mkname.init.get_text` | دالة |
| `مكنام_كونستانتس_SCIFI_ليتيرس` | `mkname.constants.SCIFI_LETTERS` | ثابت |
| `مكنام_كونستانتس_بونكتواتيون` | `mkname.constants.PUNCTUATION` | ثابت |
| `مكنام_كونستانتس_فويلس` | `mkname.constants.VOWELS` | ثابت |
| `مكنام_كونستانتس_كونسونانتس` | `mkname.constants.CONSONANTS` | ثابت |
| `مكنام_مكنام_SCIFI_ليتيرس` | `mkname.mkname.SCIFI_LETTERS` | ثابت |
| `مكنام_مكنام_بونكتواتيون` | `mkname.mkname.PUNCTUATION` | ثابت |
| `مكنام_مكنام_فويلس` | `mkname.mkname.VOWELS` | ثابت |
| `مكنام_مكنام_كونسونانتس` | `mkname.mkname.CONSONANTS` | ثابت |
| `مكنام_مود_SCIFI_ليتيرس` | `mkname.mod.SCIFI_LETTERS` | ثابت |
| `مكنام_مود_بونكتواتيون` | `mkname.mod.PUNCTUATION` | ثابت |
| `مكنام_مود_فويلس` | `mkname.mod.VOWELS` | ثابت |
| `مكنام_مود_كونسونانتس` | `mkname.mod.CONSONANTS` | ثابت |
| `مكنام_وتيليتي_فويلس` | `mkname.utility.VOWELS` | ثابت |
| `مكنام_وتيليتي_كونسونانتس` | `mkname.utility.CONSONANTS` | ثابت |
| `مكنام_ينيت_DB_NAME` | `mkname.init.DB_NAME` | ثابت |
| `مكنام_ينيت_ديفاولتس_CONF_NAME` | `mkname.init.DEFAULTS_CONF_NAME` | ثابت |
