Last updated: 2026-12-02

# مكتبة emcee للغة APL

عينات MCMC الاحتمالية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `emcee`.

## التثبيت

```
عمار مكتبة تحميل emcee
```

أو من داخل مشروعك:

```apl
استورد emcee
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `emcee`، فلازم تكون متسطبة:

```
pip install emcee
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 70، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مضيف_اوتوكور_التالي_بو_تو` | `emcee.autocorr.next_pow_two` | دالة |
| `مضيف_اوتوكور_اوتو_نافذة` | `emcee.autocorr.auto_window` | دالة |
| `مضيف_اوتوكور_اوتوكور_خطأ` | `emcee.autocorr.AutocorrError` | دالة |
| `مضيف_اوتوكور_فونكتيون_1_د` | `emcee.autocorr.function_1d` | دالة |
| `مضيف_اوتوكور_ينتيجراتيد_وقت` | `emcee.autocorr.integrated_time` | دالة |
| `مضيف_بار_جلب_بروجريس_بار` | `emcee.pbar.get_progress_bar` | دالة |
| `مضيف_باكيندس_باكيند_باكيند` | `emcee.backends.backend.Backend` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_جرو` | `emcee.backends.backend.Backend.grow` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_جلب_آخر_عينة` | `emcee.backends.backend.Backend.get_last_sample` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_جلب_اوتوكور_وقت` | `emcee.backends.backend.Backend.get_autocorr_time` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_جلب_بلوبس` | `emcee.backends.backend.Backend.get_blobs` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_جلب_سجل_بروب` | `emcee.backends.backend.Backend.get_log_prob` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_جلب_سلسلة` | `emcee.backends.backend.Backend.get_chain` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_جلب_قيمة` | `emcee.backends.backend.Backend.get_value` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_ريسيت` | `emcee.backends.backend.Backend.reset` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_ساف_ستيب` | `emcee.backends.backend.Backend.save_step` | دالة |
| `مضيف_باكيندس_باكيند_باكيند_يملك_بلوبس` | `emcee.backends.backend.Backend.has_blobs` | دالة |
| `مضيف_باكيندس_جلب_تيست_باكيندس` | `emcee.backends.get_test_backends` | دالة |
| `مضيف_باكيندس_هدف_HDF_باكيند` | `emcee.backends.hdf.HDFBackend` | دالة |
| `مضيف_باكيندس_هدف_HDF_باكيند_افتح` | `emcee.backends.hdf.HDFBackend.open` | دالة |
| `مضيف_باكيندس_هدف_HDF_باكيند_جرو` | `emcee.backends.hdf.HDFBackend.grow` | دالة |
| `مضيف_باكيندس_هدف_HDF_باكيند_جلب_قيمة` | `emcee.backends.hdf.HDFBackend.get_value` | دالة |
| `مضيف_باكيندس_هدف_HDF_باكيند_ريسيت` | `emcee.backends.hdf.HDFBackend.reset` | دالة |
| `مضيف_باكيندس_هدف_HDF_باكيند_ساف_ستيب` | `emcee.backends.hdf.HDFBackend.save_step` | دالة |
| `مضيف_باكيندس_هدف_HDF_باكيند_يملك_بلوبس` | `emcee.backends.hdf.HDFBackend.has_blobs` | دالة |
| `مضيف_باكيندس_هدف_تيمب_HDF_باكيند` | `emcee.backends.hdf.TempHDFBackend` | دالة |
| `مضيف_باكيندس_هدف_دويس_هدف_5_سوبورت_لونجداوبل` | `emcee.backends.hdf.does_hdf5_support_longdouble` | دالة |
| `مضيف_بتسامبلير_PT_سامبلير` | `emcee.ptsampler.PTSampler` | دالة |
| `مضيف_حالة_حالة` | `emcee.state.State` | دالة |
| `مضيف_مبي_بول_MPI_بول` | `emcee.mpi_pool.MPIPool` | دالة |
| `مضيف_موديل_موديل` | `emcee.model.Model` | دالة |
| `مضيف_موفيس_جاوسيان_جاوسيان_موف` | `emcee.moves.gaussian.GaussianMove` | دالة |
| `مضيف_موفيس_دي_DE_موف` | `emcee.moves.de.DEMove` | دالة |
| `مضيف_موفيس_دي_DE_موف_جلب_بروبوسال` | `emcee.moves.de.DEMove.get_proposal` | دالة |
| `مضيف_موفيس_دي_DE_موف_سيتوب` | `emcee.moves.de.DEMove.setup` | دالة |
| `مضيف_موفيس_دي_سنوكير_DE_سنوكير_موف` | `emcee.moves.de_snooker.DESnookerMove` | دالة |
| `مضيف_موفيس_دي_سنوكير_DE_سنوكير_موف_جلب_بروبوسال` | `emcee.moves.de_snooker.DESnookerMove.get_proposal` | دالة |
| `مضيف_موفيس_ريد_بلوي_ريد_بلوي_موف` | `emcee.moves.red_blue.RedBlueMove` | دالة |
| `مضيف_موفيس_ريد_بلوي_ريد_بلوي_موف_بروبوس` | `emcee.moves.red_blue.RedBlueMove.propose` | دالة |
| `مضيف_موفيس_ريد_بلوي_ريد_بلوي_موف_جلب_بروبوسال` | `emcee.moves.red_blue.RedBlueMove.get_proposal` | دالة |
| `مضيف_موفيس_ريد_بلوي_ريد_بلوي_موف_سيتوب` | `emcee.moves.red_blue.RedBlueMove.setup` | دالة |
| `مضيف_موفيس_ستريتش_ستريتش_موف` | `emcee.moves.stretch.StretchMove` | دالة |
| `مضيف_موفيس_ستريتش_ستريتش_موف_جلب_بروبوسال` | `emcee.moves.stretch.StretchMove.get_proposal` | دالة |
| `مضيف_موفيس_كد_KDE_موف` | `emcee.moves.kde.KDEMove` | دالة |
| `مضيف_موفيس_كد_KDE_موف_جلب_بروبوسال` | `emcee.moves.kde.KDEMove.get_proposal` | دالة |
| `مضيف_موفيس_مه_MH_موف` | `emcee.moves.mh.MHMove` | دالة |
| `مضيف_موفيس_مه_MH_موف_بروبوس` | `emcee.moves.mh.MHMove.propose` | دالة |
| `مضيف_موفيس_موف_موف` | `emcee.moves.move.Move` | دالة |
| `مضيف_موفيس_موف_موف_تون` | `emcee.moves.move.Move.tune` | دالة |
| `مضيف_موفيس_موف_موف_حدّث` | `emcee.moves.move.Move.update` | دالة |
| `مضيف_موفيس_والك_والك_موف` | `emcee.moves.walk.WalkMove` | دالة |
| `مضيف_موفيس_والك_والك_موف_جلب_بروبوسال` | `emcee.moves.walk.WalkMove.get_proposal` | دالة |
| `مضيف_وتيلس_ديبريكاتيد` | `emcee.utils.deprecated` | دالة |
| `مضيف_وتيلس_ديبريكاتيون_وارنينج` | `emcee.utils.deprecation_warning` | دالة |
| `مضيف_وتيلس_عينة_بال` | `emcee.utils.sample_ball` | دالة |
| `مضيف_وتيلس_عينة_يليبسويد` | `emcee.utils.sample_ellipsoid` | دالة |
| `مضيف_ينسيمبل_نداري_إلى_قائمة_من_ديكتس` | `emcee.ensemble.ndarray_to_list_of_dicts` | دالة |
| `مضيف_ينسيمبل_والكيرس_ينديبيندينت` | `emcee.ensemble.walkers_independent` | دالة |
| `مضيف_ينسيمبل_والكيرس_ينديبيندينت_كوف` | `emcee.ensemble.walkers_independent_cov` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير` | `emcee.ensemble.EnsembleSampler` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_آخر_عينة` | `emcee.ensemble.EnsembleSampler.get_last_sample` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_اوتوكور_وقت` | `emcee.ensemble.EnsembleSampler.get_autocorr_time` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_بلوبس` | `emcee.ensemble.EnsembleSampler.get_blobs` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_سجل_بروب` | `emcee.ensemble.EnsembleSampler.get_log_prob` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_سلسلة` | `emcee.ensemble.EnsembleSampler.get_chain` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_قيمة` | `emcee.ensemble.EnsembleSampler.get_value` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_ريسيت` | `emcee.ensemble.EnsembleSampler.reset` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_شغّل_مكمك` | `emcee.ensemble.EnsembleSampler.run_mcmc` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_عينة` | `emcee.ensemble.EnsembleSampler.sample` | دالة |
| `مضيف_ينسيمبل_ينسيمبل_سامبلير_كومبوت_سجل_بروب` | `emcee.ensemble.EnsembleSampler.compute_log_prob` | دالة |
