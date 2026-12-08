"""مولّد تلقائياً — مكتبة fuzzygrep لـ APL.

مكتبة fuzzygrep للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fuzzygrep، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUZZYGREP_FUNCS = {
    "فوزيجريب_كلي_ذاكرة_مؤقتة_إحصاءات": "fuzzygrep.cli.cache_stats",
    "فوزيجريب_كلي_ذاكرة_مؤقتة_امسح": "fuzzygrep.cli.cache_clear",
    "فوزيجريب_كلي_فيرسيون": "fuzzygrep.cli.version",
    "فوزيجريب_كلي_كلينوب": "fuzzygrep.cli.cleanup",
    "فوزيجريب_كلي_مين": "fuzzygrep.cli.main",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير": "fuzzygrep.core.cache.CacheManager",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_امسح_كل": "fuzzygrep.core.cache.CacheManager.clear_all",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_جلب_ذاكرة_مؤقتة_إحصاءات": "fuzzygrep.core.cache.CacheManager.get_cache_stats",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_جلب_سيرتش_نتيجة": "fuzzygrep.core.cache.CacheManager.get_search_result",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_جلب_ملف_هاش": "fuzzygrep.core.cache.CacheManager.get_file_hash",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_حمّل_فهرس_ذاكرة_مؤقتة": "fuzzygrep.core.cache.CacheManager.load_index_cache",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ساف_فهرس_ذاكرة_مؤقتة": "fuzzygrep.core.cache.CacheManager.save_index_cache",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ضبط_سيرتش_نتيجة": "fuzzygrep.core.cache.CacheManager.set_search_result",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_كومبوت_ملف_هاش": "fuzzygrep.core.cache.CacheManager.compute_file_hash",
    "فوزيجريب_كور_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ينفاليدات_ملف_ذاكرة_مؤقتة": "fuzzygrep.core.cache.CacheManager.invalidate_file_cache",
    "فوزيجريب_كور_سيرتشير_فوزي_سيرتشير": "fuzzygrep.core.searcher.FuzzySearcher",
    "فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_امسح_مفتاح_صفّي": "fuzzygrep.core.searcher.FuzzySearcher.clear_key_filter",
    "فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_جلب_إحصاءات": "fuzzygrep.core.searcher.FuzzySearcher.get_stats",
    "فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_جلب_قيم_فور_مفتاح": "fuzzygrep.core.searcher.FuzzySearcher.get_values_for_key",
    "فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_جلب_مفاتيح_فور_قيمة": "fuzzygrep.core.searcher.FuzzySearcher.get_keys_for_value",
    "فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_ريلود": "fuzzygrep.core.searcher.FuzzySearcher.reload",
    "فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_سيرتش": "fuzzygrep.core.searcher.FuzzySearcher.search",
    "فوزيجريب_كور_سيرتشير_فوزي_سيرتشير_ضبط_مفتاح_صفّي": "fuzzygrep.core.searcher.FuzzySearcher.set_key_filter",
    "فوزيجريب_كور_لوديرس_بيانات_لودير": "fuzzygrep.core.loaders.DataLoader",
    "فوزيجريب_كور_لوديرس_بيانات_لودير_تدفق": "fuzzygrep.core.loaders.DataLoader.stream",
    "فوزيجريب_كور_لوديرس_بيانات_لودير_جلب_ملف_حجم": "fuzzygrep.core.loaders.DataLoader.get_file_size",
    "فوزيجريب_كور_لوديرس_بيانات_لودير_حمّل": "fuzzygrep.core.loaders.DataLoader.load",
    "فوزيجريب_كور_لوديرس_بيانات_لودير_شاولد_وس_ستريمينج": "fuzzygrep.core.loaders.DataLoader.should_use_streaming",
    "فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور": "fuzzygrep.core.loaders.KeyValueExtractor",
    "فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_بويلد_قيمة_إلى_مفتاح_طبّق": "fuzzygrep.core.loaders.KeyValueExtractor.build_value_to_key_map",
    "فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_جلب_قيمة_حسب_مسار": "fuzzygrep.core.loaders.KeyValueExtractor.get_value_by_path",
    "فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_وبتيميز_ميموري": "fuzzygrep.core.loaders.KeyValueExtractor.optimize_memory",
    "فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_يكستراكت_قيم": "fuzzygrep.core.loaders.KeyValueExtractor.extract_values",
    "فوزيجريب_كور_لوديرس_مفتاح_قيمة_يكستراكتور_يكستراكت_مفاتيح": "fuzzygrep.core.loaders.KeyValueExtractor.extract_keys",
    "فوزيجريب_كور_ينديكسير_تريجرام_فهرس": "fuzzygrep.core.indexer.TrigramIndex",
    "فوزيجريب_كور_ينديكسير_تريجرام_فهرس_بويلد": "fuzzygrep.core.indexer.TrigramIndex.build",
    "فوزيجريب_كور_ينديكسير_تريجرام_فهرس_جلب_إحصاءات": "fuzzygrep.core.indexer.TrigramIndex.get_stats",
    "فوزيجريب_كور_ينديكسير_تريجرام_فهرس_جلب_كانديداتيس": "fuzzygrep.core.indexer.TrigramIndex.get_candidates",
    "فوزيجريب_كور_ينديكسير_تريجرام_فهرس_حجم": "fuzzygrep.core.indexer.TrigramIndex.size",
    "فوزيجريب_كور_ينديكسير_تريجرام_فهرس_سيرتش": "fuzzygrep.core.indexer.TrigramIndex.search",
    "فوزيجريب_كور_ينديكسير_فهرس_ماناجير": "fuzzygrep.core.indexer.IndexManager",
    "فوزيجريب_كور_ينديكسير_فهرس_ماناجير_امسح": "fuzzygrep.core.indexer.IndexManager.clear",
    "فوزيجريب_كور_ينديكسير_فهرس_ماناجير_بويلد_ينديسيس": "fuzzygrep.core.indexer.IndexManager.build_indices",
    "فوزيجريب_كور_ينديكسير_فهرس_ماناجير_جلب_إحصاءات": "fuzzygrep.core.indexer.IndexManager.get_stats",
    "فوزيجريب_كور_ينديكسير_فهرس_ماناجير_سيرتش_قيم": "fuzzygrep.core.indexer.IndexManager.search_values",
    "فوزيجريب_كور_ينديكسير_فهرس_ماناجير_سيرتش_مفاتيح": "fuzzygrep.core.indexer.IndexManager.search_keys",
    "فوزيجريب_كور_ينديكسير_فهرس_ماناجير_هل_ينديكسيد": "fuzzygrep.core.indexer.IndexManager.is_indexed",
    "فوزيجريب_وتيلس_تسجيل_جلب_لوجير": "fuzzygrep.utils.logging.get_logger",
    "فوزيجريب_وتيلس_تسجيل_سيتوب_لوجير": "fuzzygrep.utils.logging.setup_logger",
    "فوزيجريب_وتيلس_تسجيل_فوزي_جريب_لوجير": "fuzzygrep.utils.logging.FuzzyGrepLogger",
    "فوزيجريب_وتيلس_تسجيل_فوزي_جريب_لوجير_جلب_سجل_كونتينت": "fuzzygrep.utils.logging.FuzzyGrepLogger.get_log_content",
    "فوزيجريب_وتيلس_تسجيل_فوزي_جريب_لوجير_ضبط_فيربوس": "fuzzygrep.utils.logging.FuzzyGrepLogger.set_verbose",
    "فوزيجريب_وتيلس_تسجيل_فوزي_جريب_لوجير_كلينوب": "fuzzygrep.utils.logging.FuzzyGrepLogger.cleanup",
    "فوزيجريب_وتيلس_تسجيل_كلينوب_لوجير": "fuzzygrep.utils.logging.cleanup_logger",
    "فوزيجريب_وتيلس_يرورس_ذاكرة_مؤقتة_خطأ": "fuzzygrep.utils.errors.CacheError",
    "فوزيجريب_وتيلس_يرورس_فهرس_خطأ": "fuzzygrep.utils.errors.IndexError",
    "فوزيجريب_وتيلس_يرورس_فوزي_جريب_خطأ": "fuzzygrep.utils.errors.FuzzyGrepError",
    "فوزيجريب_وتيلس_يرورس_كونفيجوراتيون_خطأ": "fuzzygrep.utils.errors.ConfigurationError",
    "فوزيجريب_وتيلس_يرورس_ملف_نوت_فاوند_خطأ": "fuzzygrep.utils.errors.FileNotFoundError",
    "فوزيجريب_وتيلس_يرورس_ونسوبورتيد_ملف_نوع_خطأ": "fuzzygrep.utils.errors.UnsupportedFileTypeError",
    "فوزيجريب_وتيلس_يرورس_يمبتي_بيانات_خطأ": "fuzzygrep.utils.errors.EmptyDataError",
    "فوزيجريب_وتيلس_يرورس_ينفاليد_CSV_خطأ": "fuzzygrep.utils.errors.InvalidCSVError",
    "فوزيجريب_وتيلس_يرورس_ينفاليد_JSON_خطأ": "fuzzygrep.utils.errors.InvalidJSONError",
    "فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي": "fuzzygrep.ui.display.ResultsDisplay",
    "فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي_ديسبلي_تري": "fuzzygrep.ui.display.ResultsDisplay.display_tree",
    "فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي_ديسبلي_جسون": "fuzzygrep.ui.display.ResultsDisplay.display_json",
    "فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي_ديسبلي_مطابقات": "fuzzygrep.ui.display.ResultsDisplay.display_matches",
    "فوزيجريب_وي_ديسبلي_ريسولتس_ديسبلي_ديسبلي_هيستوجرام": "fuzzygrep.ui.display.ResultsDisplay.display_histogram",
    "فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير": "fuzzygrep.ui.display.ResultsExporter",
    "فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير_يكسبورت_إلى_جسون": "fuzzygrep.ui.display.ResultsExporter.export_to_json",
    "فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير_يكسبورت_إلى_كسف": "fuzzygrep.ui.display.ResultsExporter.export_to_csv",
    "فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير_يكسبورت_إلى_ماركدون": "fuzzygrep.ui.display.ResultsExporter.export_to_markdown",
    "فوزيجريب_وي_ديسبلي_ريسولتس_يكسبورتير_يكسبورت_إلى_هتمل": "fuzzygrep.ui.display.ResultsExporter.export_to_html",
    "فوزيجريب_وي_ينتيراكتيف_ديناميك_كومبليتير": "fuzzygrep.ui.interactive.DynamicCompleter",
    "فوزيجريب_وي_ينتيراكتيف_ديناميك_كومبليتير_جلب_كومبليتيونس": "fuzzygrep.ui.interactive.DynamicCompleter.get_completions",
    "فوزيجريب_وي_ينتيراكتيف_فوزي_كومبليتير": "fuzzygrep.ui.interactive.FuzzyCompleter",
    "فوزيجريب_وي_ينتيراكتيف_فوزي_كومبليتير_جلب_كومبليتيونس": "fuzzygrep.ui.interactive.FuzzyCompleter.get_completions",
    "فوزيجريب_وي_ينتيراكتيف_كوماند_كومبليتير": "fuzzygrep.ui.interactive.CommandCompleter",
    "فوزيجريب_وي_ينتيراكتيف_كوماند_كومبليتير_جلب_كومبليتيونس": "fuzzygrep.ui.interactive.CommandCompleter.get_completions",
    "فوزيجريب_وي_ينتيراكتيف_ينتيراكتيف_سيسيون": "fuzzygrep.ui.interactive.InteractiveSession",
    "فوزيجريب_وي_ينتيراكتيف_ينتيراكتيف_سيسيون_شغّل": "fuzzygrep.ui.interactive.InteractiveSession.run",
}

FUZZYGREP_CONSTS = {
    "فوزيجريب_كور_لوديرس_HAS_IJSON": "fuzzygrep.core.loaders.HAS_IJSON",
    "فوزيجريب_كور_لوديرس_HAS_بانداس": "fuzzygrep.core.loaders.HAS_PANDAS",
}

IMPORT_MODULES = ['fuzzygrep', 'fuzzygrep.cli', 'fuzzygrep.core.cache', 'fuzzygrep.core.indexer', 'fuzzygrep.core.loaders', 'fuzzygrep.core.searcher', 'fuzzygrep.ui.display', 'fuzzygrep.ui.interactive', 'fuzzygrep.utils.errors', 'fuzzygrep.utils.logging']
IMPORT_CHECK = r"(?<![\w.])(?:fuzzygrep)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUZZYGREP_HELP = [
    "# fuzzygrep - مكتبة fuzzygrep للغة APL",
]

_FUZZYGREP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fuzzygrep_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUZZYGREP_CONSTS:
        return FUZZYGREP_CONSTS[word]
    if word in FUZZYGREP_FUNCS:
        return FUZZYGREP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUZZYGREP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUZZYGREP_TOKEN.sub(_fuzzygrep_replace, text)
