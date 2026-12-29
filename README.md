Last updated: 2026-12-08

# مكتبة fuzzygrep للغة APL

مكتبة fuzzygrep للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fuzzygrep`.

## التثبيت

```
عمار مكتبة تحميل fuzzygrep
```

أو من داخل مشروعك:

```apl
استورد fuzzygrep
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fuzzygrep`، فلازم تكون متسطبة:

```
pip install fuzzygrep
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 81، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوزيجريب_كلي_ذاكرة_مؤقتة_إحصاءات` | `fuzzygrep.cli.cache_stats` | دالة |
| `فوزيجريب_كلي_ذاكرة_مؤقتة_امسح` | `fuzzygrep.cli.cache_clear` | دالة |
| `فوزيجريب_كلي_فيرسيون` | `fuzzygrep.cli.version` | دالة |
| `فوزيجريب_كلي_كلينوب` | `fuzzygrep.cli.cleanup` | دالة |
| `فوزيجريب_كلي_مين` | `fuzzygrep.cli.main` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير` | `fuzzygrep.core.cache.CacheManager` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_امسح_كل` | `fuzzygrep.core.cache.CacheManager.clear_all` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_جلب_ذاكرة_مؤقتة_إحصاءات` | `fuzzygrep.core.cache.CacheManager.get_cache_stats` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_جلب_سيرتش_نتيجة` | `fuzzygrep.core.cache.CacheManager.get_search_result` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_جلب_ملف_هاش` | `fuzzygrep.core.cache.CacheManager.get_file_hash` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_حمّل_فهرس_ذاكرة_مؤقتة` | `fuzzygrep.core.cache.CacheManager.load_index_cache` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ساف_فهرس_ذاكرة_مؤقتة` | `fuzzygrep.core.cache.CacheManager.save_index_cache` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ضبط_سيرتش_نتيجة` | `fuzzygrep.core.cache.CacheManager.set_search_result` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_كومبوت_ملف_هاش` | `fuzzygrep.core.cache.CacheManager.compute_file_hash` | دالة |
| `فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ينفاليدات_ملف_ذاكرة_مؤقتة` | `fuzzygrep.core.cache.CacheManager.invalidate_file_cache` | دالة |
| `فوزيجريب_كور_سيرتشير_فوزي_سيرتشير` | `fuzzygrep.core.searcher.FuzzySearcher` | دالة |
| `فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_امسح_مفتاح_صفّي` | `fuzzygrep.core.searcher.FuzzySearcher.clear_key_filter` | دالة |
| `فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_جلب_إحصاءات` | `fuzzygrep.core.searcher.FuzzySearcher.get_stats` | دالة |
| `فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_جلب_قيم_فور_مفتاح` | `fuzzygrep.core.searcher.FuzzySearcher.get_values_for_key` | دالة |
| `فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_جلب_مفاتيح_فور_قيمة` | `fuzzygrep.core.searcher.FuzzySearcher.get_keys_for_value` | دالة |
| `فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_ريلود` | `fuzzygrep.core.searcher.FuzzySearcher.reload` | دالة |
| `فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_سيرتش` | `fuzzygrep.core.searcher.FuzzySearcher.search` | دالة |
| `فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_ضبط_مفتاح_صفّي` | `fuzzygrep.core.searcher.FuzzySearcher.set_key_filter` | دالة |
| `فوزيجريب_كور_لوديرس_بيانات_لودير` | `fuzzygrep.core.loaders.DataLoader` | دالة |
| `فوزيجريب_كور_لوديرس_بيانات_لودير_تدفق` | `fuzzygrep.core.loaders.DataLoader.stream` | دالة |
| `فوزيجريب_كور_لوديرس_بيانات_لودير_جلب_ملف_حجم` | `fuzzygrep.core.loaders.DataLoader.get_file_size` | دالة |
| `فوزيجريب_كور_لوديرس_بيانات_لودير_حمّل` | `fuzzygrep.core.loaders.DataLoader.load` | دالة |
| `فوزيجريب_كور_لوديرس_بيانات_لودير_شاولد_وس_ستريمينج` | `fuzzygrep.core.loaders.DataLoader.should_use_streaming` | دالة |
| `فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور` | `fuzzygrep.core.loaders.KeyValueExtractor` | دالة |
| `فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_بويلد_قيمة_إلى_مفتاح_طبّق` | `fuzzygrep.core.loaders.KeyValueExtractor.build_value_to_key_map` | دالة |
| `فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_جلب_قيمة_حسب_مسار` | `fuzzygrep.core.loaders.KeyValueExtractor.get_value_by_path` | دالة |
| `فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_وبتيميز_ميموري` | `fuzzygrep.core.loaders.KeyValueExtractor.optimize_memory` | دالة |
| `فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_يكستراكت_قيم` | `fuzzygrep.core.loaders.KeyValueExtractor.extract_values` | دالة |
| `فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_يكستراكت_مفاتيح` | `fuzzygrep.core.loaders.KeyValueExtractor.extract_keys` | دالة |
| `فوزيجريب_كور_ينديكسير_تريجرام_فهرس` | `fuzzygrep.core.indexer.TrigramIndex` | دالة |
| `فوزيجريب_كور_ينديكسير_تريجرام_فهرس_بويلد` | `fuzzygrep.core.indexer.TrigramIndex.build` | دالة |
| `فوزيجريب_كور_ينديكسير_تريجرام_فهرس_جلب_إحصاءات` | `fuzzygrep.core.indexer.TrigramIndex.get_stats` | دالة |
| `فوزيجريب_كور_ينديكسير_تريجرام_فهرس_جلب_كانديداتيس` | `fuzzygrep.core.indexer.TrigramIndex.get_candidates` | دالة |
| `فوزيجريب_كور_ينديكسير_تريجرام_فهرس_حجم` | `fuzzygrep.core.indexer.TrigramIndex.size` | دالة |
| `فوزيجريب_كور_ينديكسير_تريجرام_فهرس_سيرتش` | `fuzzygrep.core.indexer.TrigramIndex.search` | دالة |
| `فوزيجريب_كور_ينديكسير_فهرس_ماناجير` | `fuzzygrep.core.indexer.IndexManager` | دالة |
| `فوزيجريب_كور_ينديكسير_فهرس_ماناجير_امسح` | `fuzzygrep.core.indexer.IndexManager.clear` | دالة |
| `فوزيجريب_كور_ينديكسير_فهرس_ماناجير_بويلد_ينديسيس` | `fuzzygrep.core.indexer.IndexManager.build_indices` | دالة |
| `فوزيجريب_كور_ينديكسير_فهرس_ماناجير_جلب_إحصاءات` | `fuzzygrep.core.indexer.IndexManager.get_stats` | دالة |
| `فوزيجريب_كور_ينديكسير_فهرس_ماناجير_سيرتش_قيم` | `fuzzygrep.core.indexer.IndexManager.search_values` | دالة |
| `فوزيجريب_كور_ينديكسير_فهرس_ماناجير_سيرتش_مفاتيح` | `fuzzygrep.core.indexer.IndexManager.search_keys` | دالة |
| `فوزيجريب_كور_ينديكسير_فهرس_ماناجير_هل_ينديكسيد` | `fuzzygrep.core.indexer.IndexManager.is_indexed` | دالة |
| `فوزيجريب_وتيلس_تسجيل_جلب_لوجير` | `fuzzygrep.utils.logging.get_logger` | دالة |
| `فوزيجريب_وتيلس_تسجيل_سيتوب_لوجير` | `fuzzygrep.utils.logging.setup_logger` | دالة |
| `فوزيجريب_وتيلس_تسجيل_فوزي_جريب_لوجير` | `fuzzygrep.utils.logging.FuzzyGrepLogger` | دالة |
| `فوزيجريب_وتيلس_تسجيل_فوزي_جريب_لوجير_جلب_سجل_كونتينت` | `fuzzygrep.utils.logging.FuzzyGrepLogger.get_log_content` | دالة |
| `فوزيجريب_وتيلس_تسجيل_فوزي_جريب_لوجير_ضبط_فيربوس` | `fuzzygrep.utils.logging.FuzzyGrepLogger.set_verbose` | دالة |
| `فوزيجريب_وتيلس_تسجيل_فوزي_جريب_لوجير_كلينوب` | `fuzzygrep.utils.logging.FuzzyGrepLogger.cleanup` | دالة |
| `فوزيجريب_وتيلس_تسجيل_كلينوب_لوجير` | `fuzzygrep.utils.logging.cleanup_logger` | دالة |
| `فوزيجريب_وتيلس_يرورس_ذاكرة_مؤقتة_خطأ` | `fuzzygrep.utils.errors.CacheError` | دالة |
| `فوزيجريب_وتيلس_يرورس_فهرس_خطأ` | `fuzzygrep.utils.errors.IndexError` | دالة |
| `فوزيجريب_وتيلس_يرورس_فوزي_جريب_خطأ` | `fuzzygrep.utils.errors.FuzzyGrepError` | دالة |
| `فوزيجريب_وتيلس_يرورس_كونفيجوراتيون_خطأ` | `fuzzygrep.utils.errors.ConfigurationError` | دالة |
| `فوزيجريب_وتيلس_يرورس_ملف_نوت_فاوند_خطأ` | `fuzzygrep.utils.errors.FileNotFoundError` | دالة |
| `فوزيجريب_وتيلس_يرورس_ونسوبورتيد_ملف_نوع_خطأ` | `fuzzygrep.utils.errors.UnsupportedFileTypeError` | دالة |
| `فوزيجريب_وتيلس_يرورس_يمبتي_بيانات_خطأ` | `fuzzygrep.utils.errors.EmptyDataError` | دالة |
| `فوزيجريب_وتيلس_يرورس_ينفاليد_CSV_خطأ` | `fuzzygrep.utils.errors.InvalidCSVError` | دالة |
| `فوزيجريب_وتيلس_يرورس_ينفاليد_JSON_خطأ` | `fuzzygrep.utils.errors.InvalidJSONError` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي` | `fuzzygrep.ui.display.ResultsDisplay` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي_ديسبلي_تري` | `fuzzygrep.ui.display.ResultsDisplay.display_tree` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي_ديسبلي_جسون` | `fuzzygrep.ui.display.ResultsDisplay.display_json` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي_ديسبلي_مطابقات` | `fuzzygrep.ui.display.ResultsDisplay.display_matches` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي_ديسبلي_هيستوجرام` | `fuzzygrep.ui.display.ResultsDisplay.display_histogram` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير` | `fuzzygrep.ui.display.ResultsExporter` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير_يكسبورت_إلى_جسون` | `fuzzygrep.ui.display.ResultsExporter.export_to_json` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير_يكسبورت_إلى_كسف` | `fuzzygrep.ui.display.ResultsExporter.export_to_csv` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير_يكسبورت_إلى_ماركدون` | `fuzzygrep.ui.display.ResultsExporter.export_to_markdown` | دالة |
| `فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير_يكسبورت_إلى_هتمل` | `fuzzygrep.ui.display.ResultsExporter.export_to_html` | دالة |
| `فوزيجريب_وي_ينتيراكتيف_ديناميك_كومبليتير` | `fuzzygrep.ui.interactive.DynamicCompleter` | دالة |
| `فوزيجريب_وي_ينتيراكتيف_ديناميك_كومبليتير_جلب_كومبليتيونس` | `fuzzygrep.ui.interactive.DynamicCompleter.get_completions` | دالة |
| `فوزيجريب_وي_ينتيراكتيف_فوزي_كومبليتير` | `fuzzygrep.ui.interactive.FuzzyCompleter` | دالة |
| `فوزيجريب_وي_ينتيراكتيف_فوزي_كومبليتير_جلب_كومبليتيونس` | `fuzzygrep.ui.interactive.FuzzyCompleter.get_completions` | دالة |
| `فوزيجريب_وي_ينتيراكتيف_كوماند_كومبليتير` | `fuzzygrep.ui.interactive.CommandCompleter` | دالة |
| `فوزيجريب_وي_ينتيراكتيف_كوماند_كومبليتير_جلب_كومبليتيونس` | `fuzzygrep.ui.interactive.CommandCompleter.get_completions` | دالة |
| `فوزيجريب_وي_ينتيراكتيف_ينتيراكتيف_سيسيون` | `fuzzygrep.ui.interactive.InteractiveSession` | دالة |
| `فوزيجريب_وي_ينتيراكتيف_ينتيراكتيف_سيسيون_شغّل` | `fuzzygrep.ui.interactive.InteractiveSession.run` | دالة |
| `فوزيجريب_كور_لوديرس_HAS_IJSON` | `fuzzygrep.core.loaders.HAS_IJSON` | ثابت |
| `فوزيجريب_كور_لوديرس_HAS_بانداس` | `fuzzygrep.core.loaders.HAS_PANDAS` | ثابت |
