# مكتبة arpabo للغة APL

مكتبة arpabo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `arpabo`.

## التثبيت

```
عمار مكتبة تحميل arpabo
```

أو من داخل مشروعك:

```apl
استورد arpabo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `arpabo`، فلازم تكون متسطبة:

```
pip install arpabo
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 88، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اربابو_اربا_يو_اكتب_اربا` | `arpabo.arpa_io.write_arpa` | دالة |
| `اربابو_اربا_يو_اكتب_اربا_ملف` | `arpabo.arpa_io.write_arpa_file` | دالة |
| `اربابو_اربا_يو_جلب_نجرام_بروب` | `arpabo.arpa_io.get_ngram_prob` | دالة |
| `اربابو_اربا_يو_حمّل_اربا_ملف` | `arpabo.arpa_io.load_arpa_file` | دالة |
| `اربابو_بريسيتس_برينت_بريسيتس` | `arpabo.presets.print_presets` | دالة |
| `اربابو_بريسيتس_جلب_بريسيت` | `arpabo.presets.get_preset` | دالة |
| `اربابو_بريسيتس_قائمة_بريسيتس` | `arpabo.presets.list_presets` | دالة |
| `اربابو_بيانات_جلب_بيانات_مسار` | `arpabo.data.get_data_path` | دالة |
| `اربابو_بيانات_جلب_يكسامبل_كوربوس` | `arpabo.data.get_example_corpus` | دالة |
| `اربابو_بيانات_قائمة_يكسامبل_كوربورا` | `arpabo.data.list_example_corpora` | دالة |
| `اربابو_ديبوج_برينت_إحصاءات` | `arpabo.debug.print_stats` | دالة |
| `اربابو_ديبوج_ديبوج_سينتينك` | `arpabo.debug.debug_sentence` | دالة |
| `اربابو_ديبوج_كومبوت_بيربليكسيتي` | `arpabo.debug.compute_perplexity` | دالة |
| `اربابو_ديبوج_ينتيراكتيف_ديبوج` | `arpabo.debug.interactive_debug` | دالة |
| `اربابو_سموثينج_أساس_سموثينج_ميثود` | `arpabo.smoothing.base.SmoothingMethod` | دالة |
| `اربابو_سموثينج_أساس_سموثينج_ميثود_كومبوت_بروبابيليتيس` | `arpabo.smoothing.base.SmoothingMethod.compute_probabilities` | دالة |
| `اربابو_سموثينج_أساس_سموثينج_ميثود_نيدس_باكوف_ويغتس` | `arpabo.smoothing.base.SmoothingMethod.needs_backoff_weights` | دالة |
| `اربابو_سموثينج_إنشاء_سموثير` | `arpabo.smoothing.create_smoother` | دالة |
| `اربابو_سموثينج_جود_تورينج_جود_تورينج_سموثير` | `arpabo.smoothing.good_turing.GoodTuringSmoother` | دالة |
| `اربابو_سموثينج_جود_تورينج_جود_تورينج_سموثير_كومبوت_بروبابيليتيس` | `arpabo.smoothing.good_turing.GoodTuringSmoother.compute_probabilities` | دالة |
| `اربابو_سموثينج_جود_تورينج_جود_تورينج_سموثير_نيدس_باكوف_ويغتس` | `arpabo.smoothing.good_turing.GoodTuringSmoother.needs_backoff_weights` | دالة |
| `اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير` | `arpabo.smoothing.katz_backoff.KatzBackoffSmoother` | دالة |
| `اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير_كومبوت_بروبابيليتيس` | `arpabo.smoothing.katz_backoff.KatzBackoffSmoother.compute_probabilities` | دالة |
| `اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير_نيدس_باكوف_ويغتس` | `arpabo.smoothing.katz_backoff.KatzBackoffSmoother.needs_backoff_weights` | دالة |
| `اربابو_سموثينج_كنيسير_ني_كنيسير_ني_سموثير` | `arpabo.smoothing.kneser_ney.KneserNeySmoother` | دالة |
| `اربابو_سموثينج_كنيسير_ني_كنيسير_ني_سموثير_كومبوت_بروبابيليتيس` | `arpabo.smoothing.kneser_ney.KneserNeySmoother.compute_probabilities` | دالة |
| `اربابو_سموثينج_كنيسير_ني_كنيسير_ني_سموثير_نيدس_باكوف_ويغتس` | `arpabo.smoothing.kneser_ney.KneserNeySmoother.needs_backoff_weights` | دالة |
| `اربابو_سموثينج_وتيلس_ضبط_نجرام_بروب` | `arpabo.smoothing.utils.set_ngram_prob` | دالة |
| `اربابو_سموثينج_وتيلس_كومبوت_سيمبل_باكوف_ويغتس` | `arpabo.smoothing.utils.compute_simple_backoff_weights` | دالة |
| `اربابو_كروسفال_برينت_كف_ريسولتس` | `arpabo.crossval.print_cv_results` | دالة |
| `اربابو_كروسفال_كروس_فاليدات` | `arpabo.crossval.cross_validate` | دالة |
| `اربابو_كلي_مين` | `arpabo.cli.main` | دالة |
| `اربابو_كلي_نورماليز_مين` | `arpabo.cli_normalize.main` | دالة |
| `اربابو_كومباريسون_برينت_سموثينج_كومباريسون` | `arpabo.comparison.print_smoothing_comparison` | دالة |
| `اربابو_كومباريسون_برينت_وبتيميزاتيون_ريسولتس` | `arpabo.comparison.print_optimization_results` | دالة |
| `اربابو_كومباريسون_بلوت_وبتيميزاتيون_ريسولتس` | `arpabo.comparison.plot_optimization_results` | دالة |
| `اربابو_كومباريسون_جلب_وبتيميزاتيون_بريسيت` | `arpabo.comparison.get_optimization_preset` | دالة |
| `اربابو_كومباريسون_كومبار_سموثينج_ميثودس` | `arpabo.comparison.compare_smoothing_methods` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون` | `arpabo.comparison.ModelComparison` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_أضف_ونيفورم_باسيلين` | `arpabo.comparison.ModelComparison.add_uniform_baseline` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_برينت_ريكومينداتيون` | `arpabo.comparison.ModelComparison.print_recommendation` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_برينت_كومباريسون` | `arpabo.comparison.ModelComparison.print_comparison` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_ترين_ورديرس` | `arpabo.comparison.ModelComparison.train_orders` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_جلب_موديل` | `arpabo.comparison.ModelComparison.get_model` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_جلب_يفالواتيون` | `arpabo.comparison.ModelComparison.get_evaluation` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_ريكوميند` | `arpabo.comparison.ModelComparison.recommend` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_سوماري` | `arpabo.comparison.ModelComparison.summary` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_قائمة_موديلس` | `arpabo.comparison.ModelComparison.list_models` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_يفالوات` | `arpabo.comparison.ModelComparison.evaluate` | دالة |
| `اربابو_كومباريسون_موديل_كومباريسون_يكسبورت_فور_وبتيميزاتيون` | `arpabo.comparison.ModelComparison.export_for_optimization` | دالة |
| `اربابو_كومباريسون_وبتيميز_هيبيرباراميتيرس` | `arpabo.comparison.optimize_hyperparameters` | دالة |
| `اربابو_كونفيرت_إلى_بوكيتسفينكس_بيناري` | `arpabo.convert.to_pocketsphinx_binary` | دالة |
| `اربابو_كونفيرت_إلى_كالدي_فست` | `arpabo.convert.to_kaldi_fst` | دالة |
| `اربابو_كونفيرت_تشيك_كونفيرسيون_تولس` | `arpabo.convert.check_conversion_tools` | دالة |
| `اربابو_كونفيرت_جد_بوكيتسفينكس_كونفيرتير` | `arpabo.convert.find_pocketsphinx_converter` | دالة |
| `اربابو_كونفيرت_جد_كالدي_اربا_2_فست` | `arpabo.convert.find_kaldi_arpa2fst` | دالة |
| `اربابو_كونفيرت_كونفيرسيون_خطأ` | `arpabo.convert.ConversionError` | دالة |
| `اربابو_لم_اربا_بو_LM` | `arpabo.lm.ArpaBoLM` | دالة |
| `اربابو_لم_اربا_بو_LM_إنشاء_ونيفورم` | `arpabo.lm.ArpaBoLM.create_uniform` | دالة |
| `اربابو_لم_اربا_بو_LM_اقرأ_كلمة_ملف` | `arpabo.lm.ArpaBoLM.read_word_file` | دالة |
| `اربابو_لم_اربا_بو_LM_اقرأ_كوربوس` | `arpabo.lm.ArpaBoLM.read_corpus` | دالة |
| `اربابو_لم_اربا_بو_LM_اقرأ_كوربوس_سطر` | `arpabo.lm.ArpaBoLM.read_corpus_line` | دالة |
| `اربابو_لم_اربا_بو_LM_اكتب` | `arpabo.lm.ArpaBoLM.write` | دالة |
| `اربابو_لم_اربا_بو_LM_اكتب_ملف` | `arpabo.lm.ArpaBoLM.write_file` | دالة |
| `اربابو_لم_اربا_بو_LM_باكوف_معدل` | `arpabo.lm.ArpaBoLM.backoff_rate` | دالة |
| `اربابو_لم_اربا_بو_LM_برون_فوكابولاري` | `arpabo.lm.ArpaBoLM.prune_vocabulary` | دالة |
| `اربابو_لم_اربا_بو_LM_برينت_إحصاءات` | `arpabo.lm.ArpaBoLM.print_statistics` | دالة |
| `اربابو_لم_اربا_بو_LM_برينت_إحصاءات_2` | `arpabo.lm.ArpaBoLM.print_stats` | دالة |
| `اربابو_لم_اربا_بو_LM_برينت_بيربليكسيتي_ريسولتس` | `arpabo.lm.ArpaBoLM.print_perplexity_results` | دالة |
| `اربابو_لم_اربا_بو_LM_بيربليكسيتي` | `arpabo.lm.ArpaBoLM.perplexity` | دالة |
| `اربابو_لم_اربا_بو_LM_جلب_إحصاءات` | `arpabo.lm.ArpaBoLM.get_statistics` | دالة |
| `اربابو_لم_اربا_بو_LM_ديبوج_سينتينك` | `arpabo.lm.ArpaBoLM.debug_sentence` | دالة |
| `اربابو_لم_اربا_بو_LM_فروم_اربا_ملف` | `arpabo.lm.ArpaBoLM.from_arpa_file` | دالة |
| `اربابو_لم_اربا_بو_LM_فروم_بريسيت` | `arpabo.lm.ArpaBoLM.from_preset` | دالة |
| `اربابو_لم_اربا_بو_LM_كومبوت` | `arpabo.lm.ArpaBoLM.compute` | دالة |
| `اربابو_لم_اربا_بو_LM_كومبوت_مولتيبل_ورديرس` | `arpabo.lm.ArpaBoLM.compute_multiple_orders` | دالة |
| `اربابو_لم_اربا_بو_LM_ينتيراكتيف_ديبوج` | `arpabo.lm.ArpaBoLM.interactive_debug` | دالة |
| `اربابو_نورماليز_كلين_نص` | `arpabo.normalize.clean_text` | دالة |
| `اربابو_نورماليز_نورماليز_توكين` | `arpabo.normalize.normalize_token` | دالة |
| `اربابو_نورماليز_نورماليز_سطر` | `arpabo.normalize.normalize_line` | دالة |
| `اربابو_نورماليز_نورماليز_كاس` | `arpabo.normalize.normalize_case` | دالة |
| `اربابو_نورماليز_نورماليز_ونيكود` | `arpabo.normalize.normalize_unicode` | دالة |
| `اربابو_وتيلس_بارس_مدى_سبيك` | `arpabo.utils.parse_range_spec` | دالة |
| `اربابو_وتيلس_بارس_وردير_سبيك` | `arpabo.utils.parse_order_spec` | دالة |
| `اربابو_ينتيربولاتيون_تون_ينتيربولاتيون_ويغتس` | `arpabo.interpolation.tune_interpolation_weights` | دالة |
| `اربابو_ينتيربولاتيون_ينتيربولاتيد_موديل` | `arpabo.interpolation.InterpolatedModel` | دالة |
| `اربابو_ينتيربولاتيون_ينتيربولاتيد_موديل_بيربليكسيتي` | `arpabo.interpolation.InterpolatedModel.perplexity` | دالة |
| `اربابو_ينتيربولاتيون_ينتيربولاتيد_موديل_جلب_ينتيربولاتيد_بروبابيليتي` | `arpabo.interpolation.InterpolatedModel.get_interpolated_probability` | دالة |
| `اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير_MAX_ديسكاونت_MASS` | `arpabo.smoothing.katz_backoff.KatzBackoffSmoother.MAX_DISCOUNT_MASS` | ثابت |
| `اربابو_سموثينج_كاتز_باكوف_كاتز_باكوف_سموثير_افتراضي_ديسكاونت_MASS` | `arpabo.smoothing.katz_backoff.KatzBackoffSmoother.DEFAULT_DISCOUNT_MASS` | ثابت |
| `اربابو_سموثينج_كنيسير_ني_كنيسير_ني_سموثير_افتراضي_ديسكاونت` | `arpabo.smoothing.kneser_ney.KneserNeySmoother.DEFAULT_DISCOUNT` | ثابت |
| `اربابو_كومباريسون_مارجينال_يمبروفيمينت_ثريشولد` | `arpabo.comparison.MARGINAL_IMPROVEMENT_THRESHOLD` | ثابت |
| `اربابو_لم_OOV_بروبابيليتي` | `arpabo.lm.OOV_PROBABILITY` | ثابت |
| `اربابو_لم_اربا_بو_LM_LOG10` | `arpabo.lm.ArpaBoLM.LOG10` | ثابت |
| `اربابو_لم_افتراضي_MAX_بيربليكسيتي_ينكريس` | `arpabo.lm.DEFAULT_MAX_PERPLEXITY_INCREASE` | ثابت |
| `اربابو_ينتيربولاتيون_OOV_بروبابيليتي` | `arpabo.interpolation.OOV_PROBABILITY` | ثابت |
