# مكتبة sqlalchemy_filters للغة APL

مكتبة sqlalchemy_filters للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sqlalchemy_filters`.

## التثبيت

```
عمار مكتبة تحميل sqlalchemy_filters
```

أو من داخل مشروعك:

```apl
استورد sqlalchemy_filters
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sqlalchemy_filters`، فلازم تكون متسطبة:

```
pip install sqlalchemy-filters
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 38، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقلالتشيمي_فيلتيرس_باجيناتيون_ابلي_باجيناتيون` | `sqlalchemy_filters.pagination.apply_pagination` | دالة |
| `سقلالتشيمي_فيلتيرس_سورتينج_ابلي_رتّب` | `sqlalchemy_filters.sorting.apply_sort` | دالة |
| `سقلالتشيمي_فيلتيرس_سورتينج_جلب_ناميد_موديلس` | `sqlalchemy_filters.sorting.get_named_models` | دالة |
| `سقلالتشيمي_فيلتيرس_سورتينج_رتّب` | `sqlalchemy_filters.sorting.Sort` | دالة |
| `سقلالتشيمي_فيلتيرس_سورتينج_رتّب_جلب_ناميد_موديلس` | `sqlalchemy_filters.sorting.Sort.get_named_models` | دالة |
| `سقلالتشيمي_فيلتيرس_سورتينج_رتّب_فورمات_فور_سقلالتشيمي` | `sqlalchemy_filters.sorting.Sort.format_for_sqlalchemy` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_ابلي_فيلتيرس` | `sqlalchemy_filters.filters.apply_filters` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_بولين_صفّي` | `sqlalchemy_filters.filters.BooleanFilter` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_بولين_صفّي_جلب_ناميد_موديلس` | `sqlalchemy_filters.filters.BooleanFilter.get_named_models` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_بولين_صفّي_فورمات_فور_سقلالتشيمي` | `sqlalchemy_filters.filters.BooleanFilter.format_for_sqlalchemy` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_بولين_فونكتيون` | `sqlalchemy_filters.filters.BooleanFunction` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_بويلد_فيلتيرس` | `sqlalchemy_filters.filters.build_filters` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_جلب_ناميد_موديلس` | `sqlalchemy_filters.filters.get_named_models` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_صفّي` | `sqlalchemy_filters.filters.Filter` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_صفّي_جلب_ناميد_موديلس` | `sqlalchemy_filters.filters.Filter.get_named_models` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_صفّي_فورمات_فور_سقلالتشيمي` | `sqlalchemy_filters.filters.Filter.format_for_sqlalchemy` | دالة |
| `سقلالتشيمي_فيلتيرس_فيلتيرس_وبيراتور` | `sqlalchemy_filters.filters.Operator` | دالة |
| `سقلالتشيمي_فيلتيرس_لودس_ابلي_لودس` | `sqlalchemy_filters.loads.apply_loads` | دالة |
| `سقلالتشيمي_فيلتيرس_لودس_جلب_ناميد_موديلس` | `sqlalchemy_filters.loads.get_named_models` | دالة |
| `سقلالتشيمي_فيلتيرس_لودس_حمّل_فقط` | `sqlalchemy_filters.loads.LoadOnly` | دالة |
| `سقلالتشيمي_فيلتيرس_لودس_حمّل_فقط_جلب_ناميد_موديلس` | `sqlalchemy_filters.loads.LoadOnly.get_named_models` | دالة |
| `سقلالتشيمي_فيلتيرس_لودس_حمّل_فقط_فورمات_فور_سقلالتشيمي` | `sqlalchemy_filters.loads.LoadOnly.format_for_sqlalchemy` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_اوتو_اربط` | `sqlalchemy_filters.models.auto_join` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_جلب_افتراضي_موديل` | `sqlalchemy_filters.models.get_default_model` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_جلب_كويري_موديلس` | `sqlalchemy_filters.models.get_query_models` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_جلب_موديل_فروم_تابل` | `sqlalchemy_filters.models.get_model_from_table` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_جلب_موديل_فروم_سبيك` | `sqlalchemy_filters.models.get_model_from_spec` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_جلب_موديل_كلاس_حسب_اسم` | `sqlalchemy_filters.models.get_model_class_by_name` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_سقلالتشيمي_فيرسيون_لت` | `sqlalchemy_filters.models.sqlalchemy_version_lt` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_فيلد` | `sqlalchemy_filters.models.Field` | دالة |
| `سقلالتشيمي_فيلتيرس_موديلس_فيلد_جلب_سقلالتشيمي_فيلد` | `sqlalchemy_filters.models.Field.get_sqlalchemy_field` | دالة |
| `سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_حمّل_فورمات` | `sqlalchemy_filters.exceptions.BadLoadFormat` | دالة |
| `سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_رتّب_فورمات` | `sqlalchemy_filters.exceptions.BadSortFormat` | دالة |
| `سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_سبيك` | `sqlalchemy_filters.exceptions.BadSpec` | دالة |
| `سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_صفّي_فورمات` | `sqlalchemy_filters.exceptions.BadFilterFormat` | دالة |
| `سقلالتشيمي_فيلتيرس_يكسيبتيونس_باد_كويري` | `sqlalchemy_filters.exceptions.BadQuery` | دالة |
| `سقلالتشيمي_فيلتيرس_يكسيبتيونس_فيلد_نوت_فاوند` | `sqlalchemy_filters.exceptions.FieldNotFound` | دالة |
| `سقلالتشيمي_فيلتيرس_يكسيبتيونس_ينفاليد_باج` | `sqlalchemy_filters.exceptions.InvalidPage` | دالة |
| `سقلالتشيمي_فيلتيرس_سورتينج_SORT_اسيندينج` | `sqlalchemy_filters.sorting.SORT_ASCENDING` | ثابت |
| `سقلالتشيمي_فيلتيرس_سورتينج_SORT_ديسيندينج` | `sqlalchemy_filters.sorting.SORT_DESCENDING` | ثابت |
