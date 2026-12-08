"""مولّد تلقائياً — مكتبة arpabo لـ APL.

مكتبة arpabo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arpabo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARPABO_FUNCS = {
    "اربابو_اربا_يو_اكتب_اربا": "arpabo.arpa_io.write_arpa",
    "اربابو_اربا_يو_اكتب_اربا_ملف": "arpabo.arpa_io.write_arpa_file",
    "اربابو_اربا_يو_جلب_نجرام_بروب": "arpabo.arpa_io.get_ngram_prob",
    "اربابو_اربا_يو_حمّل_اربا_ملف": "arpabo.arpa_io.load_arpa_file",
    "اربابو_بريسيتس_برينت_بريسيتس": "arpabo.presets.print_presets",
    "اربابو_بريسيتس_جلب_بريسيت": "arpabo.presets.get_preset",
    "اربابو_بريسيتس_قائمة_بريسيتس": "arpabo.presets.list_presets",
    "اربابو_بيانات_جلب_بيانات_مسار": "arpabo.data.get_data_path",
    "اربابو_بيانات_جلب_يكسامبل_كوربوس": "arpabo.data.get_example_corpus",
    "اربابو_بيانات_قائمة_يكسامبل_كوربورا": "arpabo.data.list_example_corpora",
    "اربابو_ديبوج_برينت_إحصاءات": "arpabo.debug.print_stats",
    "اربابو_ديبوج_ديبوج_سينتينك": "arpabo.debug.debug_sentence",
    "اربابو_ديبوج_كومبوت_بيربليكسيتي": "arpabo.debug.compute_perplexity",
    "اربابو_ديبوج_ينتيراكتيف_ديبوج": "arpabo.debug.interactive_debug",
    "اربابو_سموثينج_أساس_سموثينج_ميثود": "arpabo.smoothing.base.SmoothingMethod",
    "اربابو_سموثينج_أساس_سموثينج_ميثود_كومبوت_بروبابيليتيس": "arpabo.smoothing.base.SmoothingMethod.compute_probabilities",
    "اربابو_سموثينج_أساس_سموثينج_ميثود_نيدس_باكوف_ويغتس": "arpabo.smoothing.base.SmoothingMethod.needs_backoff_weights",
    "اربابو_سموثينج_إنشاء_سموثير": "arpabo.smoothing.create_smoother",
    "اربابو_سموثينج_جود_تورينج_جود_تورينج_سموثير": "arpabo.smoothing.good_turing.GoodTuringSmoother",
    "اربابو_سموثينج_جود_تورينج_جود_تورينج_سموثير_كومبوت_بروبابيليتيس": "arpabo.smoothing.good_turing.GoodTuringSmoother.compute_probabilities",
    "اربابو_سموثينج_جود_تورينج_جود_تورينج_سموثير_نيدس_باكوف_ويغتس": "arpabo.smoothing.good_turing.GoodTuringSmoother.needs_backoff_weights",
    "اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير": "arpabo.smoothing.katz_backoff.KatzBackoffSmoother",
    "اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير_كومبوت_بروبابيليتيس": "arpabo.smoothing.katz_backoff.KatzBackoffSmoother.compute_probabilities",
    "اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير_نيدس_باكوف_ويغتس": "arpabo.smoothing.katz_backoff.KatzBackoffSmoother.needs_backoff_weights",
    "اربابو_سموثينج_كنيسير_ني_كنيسير_ني_سموثير": "arpabo.smoothing.kneser_ney.KneserNeySmoother",
    "اربابو_سموثينج_كنيسير_ني_كنيسير_ني_سموثير_كومبوت_بروبابيليتيس": "arpabo.smoothing.kneser_ney.KneserNeySmoother.compute_probabilities",
    "اربابو_سموثينج_كنيسير_ني_كنيسير_ني_سموثير_نيدس_باكوف_ويغتس": "arpabo.smoothing.kneser_ney.KneserNeySmoother.needs_backoff_weights",
    "اربابو_سموثينج_وتيلس_ضبط_نجرام_بروب": "arpabo.smoothing.utils.set_ngram_prob",
    "اربابو_سموثينج_وتيلس_كومبوت_سيمبل_باكوف_ويغتس": "arpabo.smoothing.utils.compute_simple_backoff_weights",
    "اربابو_كروسفال_برينت_كف_ريسولتس": "arpabo.crossval.print_cv_results",
    "اربابو_كروسفال_كروس_فاليدات": "arpabo.crossval.cross_validate",
    "اربابو_كلي_مين": "arpabo.cli.main",
    "اربابو_كلي_نورماليز_مين": "arpabo.cli_normalize.main",
    "اربابو_كومباريسون_برينت_سموثينج_كومباريسون": "arpabo.comparison.print_smoothing_comparison",
    "اربابو_كومباريسون_برينت_وبتيميزاتيون_ريسولتس": "arpabo.comparison.print_optimization_results",
    "اربابو_كومباريسون_بلوت_وبتيميزاتيون_ريسولتس": "arpabo.comparison.plot_optimization_results",
    "اربابو_كومباريسون_جلب_وبتيميزاتيون_بريسيت": "arpabo.comparison.get_optimization_preset",
    "اربابو_كومباريسون_كومبار_سموثينج_ميثودس": "arpabo.comparison.compare_smoothing_methods",
    "اربابو_كومباريسون_موديل_كومباريسون": "arpabo.comparison.ModelComparison",
    "اربابو_كومباريسون_موديل_كومباريسون_أضف_ونيفورم_باسيلين": "arpabo.comparison.ModelComparison.add_uniform_baseline",
    "اربابو_كومباريسون_موديل_كومباريسون_برينت_ريكومينداتيون": "arpabo.comparison.ModelComparison.print_recommendation",
    "اربابو_كومباريسون_موديل_كومباريسون_برينت_كومباريسون": "arpabo.comparison.ModelComparison.print_comparison",
    "اربابو_كومباريسون_موديل_كومباريسون_ترين_ورديرس": "arpabo.comparison.ModelComparison.train_orders",
    "اربابو_كومباريسون_موديل_كومباريسون_جلب_موديل": "arpabo.comparison.ModelComparison.get_model",
    "اربابو_كومباريسون_موديل_كومباريسون_جلب_يفالواتيون": "arpabo.comparison.ModelComparison.get_evaluation",
    "اربابو_كومباريسون_موديل_كومباريسون_ريكوميند": "arpabo.comparison.ModelComparison.recommend",
    "اربابو_كومباريسون_موديل_كومباريسون_سوماري": "arpabo.comparison.ModelComparison.summary",
    "اربابو_كومباريسون_موديل_كومباريسون_قائمة_موديلس": "arpabo.comparison.ModelComparison.list_models",
    "اربابو_كومباريسون_موديل_كومباريسون_يفالوات": "arpabo.comparison.ModelComparison.evaluate",
    "اربابو_كومباريسون_موديل_كومباريسون_يكسبورت_فور_وبتيميزاتيون": "arpabo.comparison.ModelComparison.export_for_optimization",
    "اربابو_كومباريسون_وبتيميز_هيبيرباراميتيرس": "arpabo.comparison.optimize_hyperparameters",
    "اربابو_كونفيرت_إلى_بوكيتسفينكس_بيناري": "arpabo.convert.to_pocketsphinx_binary",
    "اربابو_كونفيرت_إلى_كالدي_فست": "arpabo.convert.to_kaldi_fst",
    "اربابو_كونفيرت_تشيك_كونفيرسيون_تولس": "arpabo.convert.check_conversion_tools",
    "اربابو_كونفيرت_جد_بوكيتسفينكس_كونفيرتير": "arpabo.convert.find_pocketsphinx_converter",
    "اربابو_كونفيرت_جد_كالدي_اربا_2_فست": "arpabo.convert.find_kaldi_arpa2fst",
    "اربابو_كونفيرت_كونفيرسيون_خطأ": "arpabo.convert.ConversionError",
    "اربابو_لم_اربا_بو_LM": "arpabo.lm.ArpaBoLM",
    "اربابو_لم_اربا_بو_LM_إنشاء_ونيفورم": "arpabo.lm.ArpaBoLM.create_uniform",
    "اربابو_لم_اربا_بو_LM_اقرأ_كلمة_ملف": "arpabo.lm.ArpaBoLM.read_word_file",
    "اربابو_لم_اربا_بو_LM_اقرأ_كوربوس": "arpabo.lm.ArpaBoLM.read_corpus",
    "اربابو_لم_اربا_بو_LM_اقرأ_كوربوس_سطر": "arpabo.lm.ArpaBoLM.read_corpus_line",
    "اربابو_لم_اربا_بو_LM_اكتب": "arpabo.lm.ArpaBoLM.write",
    "اربابو_لم_اربا_بو_LM_اكتب_ملف": "arpabo.lm.ArpaBoLM.write_file",
    "اربابو_لم_اربا_بو_LM_باكوف_معدل": "arpabo.lm.ArpaBoLM.backoff_rate",
    "اربابو_لم_اربا_بو_LM_برون_فوكابولاري": "arpabo.lm.ArpaBoLM.prune_vocabulary",
    "اربابو_لم_اربا_بو_LM_برينت_إحصاءات": "arpabo.lm.ArpaBoLM.print_statistics",
    "اربابو_لم_اربا_بو_LM_برينت_إحصاءات_2": "arpabo.lm.ArpaBoLM.print_stats",
    "اربابو_لم_اربا_بو_LM_برينت_بيربليكسيتي_ريسولتس": "arpabo.lm.ArpaBoLM.print_perplexity_results",
    "اربابو_لم_اربا_بو_LM_بيربليكسيتي": "arpabo.lm.ArpaBoLM.perplexity",
    "اربابو_لم_اربا_بو_LM_جلب_إحصاءات": "arpabo.lm.ArpaBoLM.get_statistics",
    "اربابو_لم_اربا_بو_LM_ديبوج_سينتينك": "arpabo.lm.ArpaBoLM.debug_sentence",
    "اربابو_لم_اربا_بو_LM_فروم_اربا_ملف": "arpabo.lm.ArpaBoLM.from_arpa_file",
    "اربابو_لم_اربا_بو_LM_فروم_بريسيت": "arpabo.lm.ArpaBoLM.from_preset",
    "اربابو_لم_اربا_بو_LM_كومبوت": "arpabo.lm.ArpaBoLM.compute",
    "اربابو_لم_اربا_بو_LM_كومبوت_مولتيبل_ورديرس": "arpabo.lm.ArpaBoLM.compute_multiple_orders",
    "اربابو_لم_اربا_بو_LM_ينتيراكتيف_ديبوج": "arpabo.lm.ArpaBoLM.interactive_debug",
    "اربابو_نورماليز_كلين_نص": "arpabo.normalize.clean_text",
    "اربابو_نورماليز_نورماليز_توكين": "arpabo.normalize.normalize_token",
    "اربابو_نورماليز_نورماليز_سطر": "arpabo.normalize.normalize_line",
    "اربابو_نورماليز_نورماليز_كاس": "arpabo.normalize.normalize_case",
    "اربابو_نورماليز_نورماليز_ونيكود": "arpabo.normalize.normalize_unicode",
    "اربابو_وتيلس_بارس_مدى_سبيك": "arpabo.utils.parse_range_spec",
    "اربابو_وتيلس_بارس_وردير_سبيك": "arpabo.utils.parse_order_spec",
    "اربابو_ينتيربولاتيون_تون_ينتيربولاتيون_ويغتس": "arpabo.interpolation.tune_interpolation_weights",
    "اربابو_ينتيربولاتيون_ينتيربولاتيد_موديل": "arpabo.interpolation.InterpolatedModel",
    "اربابو_ينتيربولاتيون_ينتيربولاتيد_موديل_بيربليكسيتي": "arpabo.interpolation.InterpolatedModel.perplexity",
    "اربابو_ينتيربولاتيون_ينتيربولاتيد_موديل_جلب_ينتيربولاتيد_بروبابيليتي": "arpabo.interpolation.InterpolatedModel.get_interpolated_probability",
}

ARPABO_CONSTS = {
    "اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير_MAX_ديسكاونت_MASS": "arpabo.smoothing.katz_backoff.KatzBackoffSmoother.MAX_DISCOUNT_MASS",
    "اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير_افتراضي_ديسكاونت_MASS": "arpabo.smoothing.katz_backoff.KatzBackoffSmoother.DEFAULT_DISCOUNT_MASS",
    "اربابو_سموثينج_كنيسير_ني_كنيسير_ني_سموثير_افتراضي_ديسكاونت": "arpabo.smoothing.kneser_ney.KneserNeySmoother.DEFAULT_DISCOUNT",
    "اربابو_كومباريسون_مارجينال_يمبروفيمينت_ثريشولد": "arpabo.comparison.MARGINAL_IMPROVEMENT_THRESHOLD",
    "اربابو_لم_OOV_بروبابيليتي": "arpabo.lm.OOV_PROBABILITY",
    "اربابو_لم_اربا_بو_LM_LOG10": "arpabo.lm.ArpaBoLM.LOG10",
    "اربابو_لم_افتراضي_MAX_بيربليكسيتي_ينكريس": "arpabo.lm.DEFAULT_MAX_PERPLEXITY_INCREASE",
    "اربابو_ينتيربولاتيون_OOV_بروبابيليتي": "arpabo.interpolation.OOV_PROBABILITY",
}

IMPORT_MODULES = ['arpabo', 'arpabo.arpa_io', 'arpabo.cli', 'arpabo.cli_normalize', 'arpabo.comparison', 'arpabo.convert', 'arpabo.crossval', 'arpabo.data', 'arpabo.debug', 'arpabo.interpolation', 'arpabo.lm', 'arpabo.normalize', 'arpabo.presets', 'arpabo.smoothing', 'arpabo.smoothing.base', 'arpabo.smoothing.good_turing', 'arpabo.smoothing.katz_backoff', 'arpabo.smoothing.kneser_ney', 'arpabo.smoothing.utils', 'arpabo.utils']
IMPORT_CHECK = r"(?<![\w.])(?:arpabo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARPABO_HELP = [
    "# arpabo - مكتبة arpabo للغة APL",
]

_ARPABO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arpabo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARPABO_CONSTS:
        return ARPABO_CONSTS[word]
    if word in ARPABO_FUNCS:
        return ARPABO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARPABO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARPABO_TOKEN.sub(_arpabo_replace, text)
