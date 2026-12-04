# مكتبة langcodes للغة APL

مكتبة langcodes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `langcodes`.

## التثبيت

```
عمار مكتبة تحميل langcodes
```

أو من داخل مشروعك:

```apl
استورد langcodes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `langcodes`، فلازم تكون متسطبة:

```
pip install langcodes
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 61، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لانجكوديس_بويلد_بيانات_اقرأ_فاليديتي_ريجيكس` | `langcodes.build_data.read_validity_regex` | دالة |
| `لانجكوديس_بويلد_بيانات_اقرأ_كلدر_سوبليمينتال` | `langcodes.build_data.read_cldr_supplemental` | دالة |
| `لانجكوديس_بويلد_بيانات_اقرأ_لانجواج_ديستانسيس` | `langcodes.build_data.read_language_distances` | دالة |
| `لانجكوديس_بويلد_بيانات_اقرأ_يانا_ريجيستري_ريبلاسيمينتس` | `langcodes.build_data.read_iana_registry_replacements` | دالة |
| `لانجكوديس_بويلد_بيانات_اقرأ_يانا_ريجيستري_سكريبتس` | `langcodes.build_data.read_iana_registry_scripts` | دالة |
| `لانجكوديس_بويلد_بيانات_اقرأ_يانا_ريجيستري_سوبريس_سكريبتس` | `langcodes.build_data.read_iana_registry_suppress_scripts` | دالة |
| `لانجكوديس_بويلد_بيانات_اقرأ_يانا_ريجيستري_ماكرولانجواجيس` | `langcodes.build_data.read_iana_registry_macrolanguages` | دالة |
| `لانجكوديس_بويلد_بيانات_اكتب_بيثون_ضبط` | `langcodes.build_data.write_python_set` | دالة |
| `لانجكوديس_بويلد_بيانات_اكتب_بيثون_قاموس` | `langcodes.build_data.write_python_dict` | دالة |
| `لانجكوديس_بويلد_بيانات_بويلد_بيانات` | `langcodes.build_data.build_data` | دالة |
| `لانجكوديس_بيست_طابق` | `langcodes.best_match` | دالة |
| `لانجكوديس_تاج_بارسير_بارس_تاج` | `langcodes.tag_parser.parse_tag` | دالة |
| `لانجكوديس_تاج_بارسير_بارس_سوبتاجس` | `langcodes.tag_parser.parse_subtags` | دالة |
| `لانجكوديس_تاج_بارسير_بارس_يكستلانج` | `langcodes.tag_parser.parse_extlang` | دالة |
| `لانجكوديس_تاج_بارسير_بارس_يكستينسيون` | `langcodes.tag_parser.parse_extension` | دالة |
| `لانجكوديس_تاج_بارسير_سوبتاج_خطأ` | `langcodes.tag_parser.subtag_error` | دالة |
| `لانجكوديس_تاج_بارسير_لانجواج_تاج_خطأ` | `langcodes.tag_parser.LanguageTagError` | دالة |
| `لانجكوديس_تاج_بارسير_نورماليز_تشاراكتيرس` | `langcodes.tag_parser.normalize_characters` | دالة |
| `لانجكوديس_تاج_بارسير_وردير_خطأ` | `langcodes.tag_parser.order_error` | دالة |
| `لانجكوديس_تاج_ديستانك` | `langcodes.tag_distance` | دالة |
| `لانجكوديس_تاج_طابق_سكور` | `langcodes.tag_match_score` | دالة |
| `لانجكوديس_تاج_هل_فاليد` | `langcodes.tag_is_valid` | دالة |
| `لانجكوديس_ريجيستري_بارسير_بارس_ريجيستري` | `langcodes.registry_parser.parse_registry` | دالة |
| `لانجكوديس_ريجيستري_بارسير_بارس_عنصر` | `langcodes.registry_parser.parse_item` | دالة |
| `لانجكوديس_ريجيستري_بارسير_بارس_ملف` | `langcodes.registry_parser.parse_file` | دالة |
| `لانجكوديس_ستاندارديز_تاج` | `langcodes.standardize_tag` | دالة |
| `لانجكوديس_كلوسيست_سوبورتيد_طابق` | `langcodes.closest_supported_match` | دالة |
| `لانجكوديس_كلوسيست_طابق` | `langcodes.closest_match` | دالة |
| `لانجكوديس_لانجواج` | `langcodes.Language` | دالة |
| `لانجكوديس_لانجواج_إلى_الفا_3` | `langcodes.Language.to_alpha3` | دالة |
| `لانجكوديس_لانجواج_إلى_تاج` | `langcodes.Language.to_tag` | دالة |
| `لانجكوديس_لانجواج_إلى_قاموس` | `langcodes.Language.to_dict` | دالة |
| `لانجكوديس_لانجواج_اسوم_سكريبت` | `langcodes.Language.assume_script` | دالة |
| `لانجكوديس_لانجواج_اوتونيم` | `langcodes.Language.autonym` | دالة |
| `لانجكوديس_لانجواج_برودير_تاجس` | `langcodes.Language.broader_tags` | دالة |
| `لانجكوديس_لانجواج_برودين` | `langcodes.Language.broaden` | دالة |
| `لانجكوديس_لانجواج_بريفير_ماكرولانجواج` | `langcodes.Language.prefer_macrolanguage` | دالة |
| `لانجكوديس_لانجواج_تيريتوري_اسم` | `langcodes.Language.territory_name` | دالة |
| `لانجكوديس_لانجواج_جد` | `langcodes.Language.find` | دالة |
| `لانجكوديس_لانجواج_جد_اسم` | `langcodes.Language.find_name` | دالة |
| `لانجكوديس_لانجواج_جلب` | `langcodes.Language.get` | دالة |
| `لانجكوديس_لانجواج_حدّث` | `langcodes.Language.update` | دالة |
| `لانجكوديس_لانجواج_حدّث_قاموس` | `langcodes.Language.update_dict` | دالة |
| `لانجكوديس_لانجواج_ديسبلي_اسم` | `langcodes.Language.display_name` | دالة |
| `لانجكوديس_لانجواج_ديستانك` | `langcodes.Language.distance` | دالة |
| `لانجكوديس_لانجواج_ديستانك_صف_ديستانك_مخزّن` | `langcodes.language_distance.tuple_distance_cached` | دالة |
| `لانجكوديس_لانجواج_ديسكريب` | `langcodes.Language.describe` | دالة |
| `لانجكوديس_لانجواج_ريجيون_اسم` | `langcodes.Language.region_name` | دالة |
| `لانجكوديس_لانجواج_سبيكينج_بوبولاتيون` | `langcodes.Language.speaking_population` | دالة |
| `لانجكوديس_لانجواج_سكريبت_اسم` | `langcodes.Language.script_name` | دالة |
| `لانجكوديس_لانجواج_سيمبليفي_سكريبت` | `langcodes.Language.simplify_script` | دالة |
| `لانجكوديس_لانجواج_طابق_سكور` | `langcodes.Language.match_score` | دالة |
| `لانجكوديس_لانجواج_فاريانت_ناميس` | `langcodes.Language.variant_names` | دالة |
| `لانجكوديس_لانجواج_فيل_ليكيلي_قيم` | `langcodes.Language.fill_likely_values` | دالة |
| `لانجكوديس_لانجواج_لانجواج_اسم` | `langcodes.Language.language_name` | دالة |
| `لانجكوديس_لانجواج_ماك` | `langcodes.Language.make` | دالة |
| `لانجكوديس_لانجواج_ماكسيميز` | `langcodes.Language.maximize` | دالة |
| `لانجكوديس_لانجواج_هل_فاليد` | `langcodes.Language.is_valid` | دالة |
| `لانجكوديس_لانجواج_وريتينج_بوبولاتيون` | `langcodes.Language.writing_population` | دالة |
| `لانجكوديس_لانجواج_يملك_اسم_بيانات` | `langcodes.Language.has_name_data` | دالة |
| `لانجكوديس_وتيل_بيانات_فيلينام` | `langcodes.util.data_filename` | دالة |
| `لانجكوديس_افتراضي_لانجواج` | `langcodes.DEFAULT_LANGUAGE` | ثابت |
| `لانجكوديس_بويلد_بيانات_جينيراتيد_هيدير` | `langcodes.build_data.GENERATED_HEADER` | ثابت |
| `لانجكوديس_تاج_بارسير_تيريتوري` | `langcodes.tag_parser.TERRITORY` | ثابت |
| `لانجكوديس_تاج_بارسير_سكريبت` | `langcodes.tag_parser.SCRIPT` | ثابت |
| `لانجكوديس_تاج_بارسير_فاريانت` | `langcodes.tag_parser.VARIANT` | ثابت |
| `لانجكوديس_تاج_بارسير_يكستلانج` | `langcodes.tag_parser.EXTLANG` | ثابت |
| `لانجكوديس_تاج_بارسير_يكستينسيون` | `langcodes.tag_parser.EXTENSION` | ثابت |
| `لانجكوديس_لانجواج_NAME_يمبورت_ميساج` | `langcodes.LANGUAGE_NAME_IMPORT_MESSAGE` | ثابت |
| `لانجكوديس_لانجواج_ديستانك_افتراضي_تيريتوري_ديستانك` | `langcodes.language_distance.DEFAULT_TERRITORY_DISTANCE` | ثابت |
| `لانجكوديس_لانجواج_ديستانك_افتراضي_سكريبت_ديستانك` | `langcodes.language_distance.DEFAULT_SCRIPT_DISTANCE` | ثابت |
| `لانجكوديس_لانجواج_ديستانك_افتراضي_لانجواج_ديستانك` | `langcodes.language_distance.DEFAULT_LANGUAGE_DISTANCE` | ثابت |
