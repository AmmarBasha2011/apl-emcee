"""مولّد تلقائياً — مكتبة emcee لـ APL.

عينات MCMC الاحتمالية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية emcee، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMCEE_FUNCS = {
    "مضيف_اوتوكور_التالي_بو_تو": "emcee.autocorr.next_pow_two",
    "مضيف_اوتوكور_اوتو_نافذة": "emcee.autocorr.auto_window",
    "مضيف_اوتوكور_اوتوكور_خطأ": "emcee.autocorr.AutocorrError",
    "مضيف_اوتوكور_فونكتيون_1_د": "emcee.autocorr.function_1d",
    "مضيف_اوتوكور_ينتيجراتيد_وقت": "emcee.autocorr.integrated_time",
    "مضيف_بار_جلب_بروجريس_بار": "emcee.pbar.get_progress_bar",
    "مضيف_باكيندس_باكيند_باكيند": "emcee.backends.backend.Backend",
    "مضيف_باكيندس_باكيند_باكيند_جرو": "emcee.backends.backend.Backend.grow",
    "مضيف_باكيندس_باكيند_باكيند_جلب_آخر_عينة": "emcee.backends.backend.Backend.get_last_sample",
    "مضيف_باكيندس_باكيند_باكيند_جلب_اوتوكور_وقت": "emcee.backends.backend.Backend.get_autocorr_time",
    "مضيف_باكيندس_باكيند_باكيند_جلب_بلوبس": "emcee.backends.backend.Backend.get_blobs",
    "مضيف_باكيندس_باكيند_باكيند_جلب_سجل_بروب": "emcee.backends.backend.Backend.get_log_prob",
    "مضيف_باكيندس_باكيند_باكيند_جلب_سلسلة": "emcee.backends.backend.Backend.get_chain",
    "مضيف_باكيندس_باكيند_باكيند_جلب_قيمة": "emcee.backends.backend.Backend.get_value",
    "مضيف_باكيندس_باكيند_باكيند_ريسيت": "emcee.backends.backend.Backend.reset",
    "مضيف_باكيندس_باكيند_باكيند_ساف_ستيب": "emcee.backends.backend.Backend.save_step",
    "مضيف_باكيندس_باكيند_باكيند_يملك_بلوبس": "emcee.backends.backend.Backend.has_blobs",
    "مضيف_باكيندس_جلب_تيست_باكيندس": "emcee.backends.get_test_backends",
    "مضيف_باكيندس_هدف_HDF_باكيند": "emcee.backends.hdf.HDFBackend",
    "مضيف_باكيندس_هدف_HDF_باكيند_افتح": "emcee.backends.hdf.HDFBackend.open",
    "مضيف_باكيندس_هدف_HDF_باكيند_جرو": "emcee.backends.hdf.HDFBackend.grow",
    "مضيف_باكيندس_هدف_HDF_باكيند_جلب_قيمة": "emcee.backends.hdf.HDFBackend.get_value",
    "مضيف_باكيندس_هدف_HDF_باكيند_ريسيت": "emcee.backends.hdf.HDFBackend.reset",
    "مضيف_باكيندس_هدف_HDF_باكيند_ساف_ستيب": "emcee.backends.hdf.HDFBackend.save_step",
    "مضيف_باكيندس_هدف_HDF_باكيند_يملك_بلوبس": "emcee.backends.hdf.HDFBackend.has_blobs",
    "مضيف_باكيندس_هدف_تيمب_HDF_باكيند": "emcee.backends.hdf.TempHDFBackend",
    "مضيف_باكيندس_هدف_دويس_هدف_5_سوبورت_لونجداوبل": "emcee.backends.hdf.does_hdf5_support_longdouble",
    "مضيف_بتسامبلير_PT_سامبلير": "emcee.ptsampler.PTSampler",
    "مضيف_حالة_حالة": "emcee.state.State",
    "مضيف_مبي_بول_MPI_بول": "emcee.mpi_pool.MPIPool",
    "مضيف_موديل_موديل": "emcee.model.Model",
    "مضيف_موفيس_جاوسيان_جاوسيان_موف": "emcee.moves.gaussian.GaussianMove",
    "مضيف_موفيس_دي_DE_موف": "emcee.moves.de.DEMove",
    "مضيف_موفيس_دي_DE_موف_جلب_بروبوسال": "emcee.moves.de.DEMove.get_proposal",
    "مضيف_موفيس_دي_DE_موف_سيتوب": "emcee.moves.de.DEMove.setup",
    "مضيف_موفيس_دي_سنوكير_DE_سنوكير_موف": "emcee.moves.de_snooker.DESnookerMove",
    "مضيف_موفيس_دي_سنوكير_DE_سنوكير_موف_جلب_بروبوسال": "emcee.moves.de_snooker.DESnookerMove.get_proposal",
    "مضيف_موفيس_ريد_بلوي_ريد_بلوي_موف": "emcee.moves.red_blue.RedBlueMove",
    "مضيف_موفيس_ريد_بلوي_ريد_بلوي_موف_بروبوس": "emcee.moves.red_blue.RedBlueMove.propose",
    "مضيف_موفيس_ريد_بلوي_ريد_بلوي_موف_جلب_بروبوسال": "emcee.moves.red_blue.RedBlueMove.get_proposal",
    "مضيف_موفيس_ريد_بلوي_ريد_بلوي_موف_سيتوب": "emcee.moves.red_blue.RedBlueMove.setup",
    "مضيف_موفيس_ستريتش_ستريتش_موف": "emcee.moves.stretch.StretchMove",
    "مضيف_موفيس_ستريتش_ستريتش_موف_جلب_بروبوسال": "emcee.moves.stretch.StretchMove.get_proposal",
    "مضيف_موفيس_كد_KDE_موف": "emcee.moves.kde.KDEMove",
    "مضيف_موفيس_كد_KDE_موف_جلب_بروبوسال": "emcee.moves.kde.KDEMove.get_proposal",
    "مضيف_موفيس_مه_MH_موف": "emcee.moves.mh.MHMove",
    "مضيف_موفيس_مه_MH_موف_بروبوس": "emcee.moves.mh.MHMove.propose",
    "مضيف_موفيس_موف_موف": "emcee.moves.move.Move",
    "مضيف_موفيس_موف_موف_تون": "emcee.moves.move.Move.tune",
    "مضيف_موفيس_موف_موف_حدّث": "emcee.moves.move.Move.update",
    "مضيف_موفيس_والك_والك_موف": "emcee.moves.walk.WalkMove",
    "مضيف_موفيس_والك_والك_موف_جلب_بروبوسال": "emcee.moves.walk.WalkMove.get_proposal",
    "مضيف_وتيلس_ديبريكاتيد": "emcee.utils.deprecated",
    "مضيف_وتيلس_ديبريكاتيون_وارنينج": "emcee.utils.deprecation_warning",
    "مضيف_وتيلس_عينة_بال": "emcee.utils.sample_ball",
    "مضيف_وتيلس_عينة_يليبسويد": "emcee.utils.sample_ellipsoid",
    "مضيف_ينسيمبل_نداري_إلى_قائمة_من_ديكتس": "emcee.ensemble.ndarray_to_list_of_dicts",
    "مضيف_ينسيمبل_والكيرس_ينديبيندينت": "emcee.ensemble.walkers_independent",
    "مضيف_ينسيمبل_والكيرس_ينديبيندينت_كوف": "emcee.ensemble.walkers_independent_cov",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير": "emcee.ensemble.EnsembleSampler",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_آخر_عينة": "emcee.ensemble.EnsembleSampler.get_last_sample",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_اوتوكور_وقت": "emcee.ensemble.EnsembleSampler.get_autocorr_time",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_بلوبس": "emcee.ensemble.EnsembleSampler.get_blobs",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_سجل_بروب": "emcee.ensemble.EnsembleSampler.get_log_prob",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_سلسلة": "emcee.ensemble.EnsembleSampler.get_chain",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_جلب_قيمة": "emcee.ensemble.EnsembleSampler.get_value",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_ريسيت": "emcee.ensemble.EnsembleSampler.reset",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_شغّل_مكمك": "emcee.ensemble.EnsembleSampler.run_mcmc",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_عينة": "emcee.ensemble.EnsembleSampler.sample",
    "مضيف_ينسيمبل_ينسيمبل_سامبلير_كومبوت_سجل_بروب": "emcee.ensemble.EnsembleSampler.compute_log_prob",
}

EMCEE_CONSTS = {
}

IMPORT_MODULES = ['emcee', 'emcee.autocorr', 'emcee.backends', 'emcee.backends.backend', 'emcee.backends.hdf', 'emcee.ensemble', 'emcee.model', 'emcee.moves.de', 'emcee.moves.de_snooker', 'emcee.moves.gaussian', 'emcee.moves.kde', 'emcee.moves.mh', 'emcee.moves.move', 'emcee.moves.red_blue', 'emcee.moves.stretch', 'emcee.moves.walk', 'emcee.mpi_pool', 'emcee.pbar', 'emcee.ptsampler', 'emcee.state', 'emcee.utils']
IMPORT_CHECK = r"(?<![\w.])(?:emcee)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMCEE_HELP = [
    "# emcee - عينات MCMC الاحتمالية",
]

_EMCEE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _emcee_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMCEE_CONSTS:
        return EMCEE_CONSTS[word]
    if word in EMCEE_FUNCS:
        return EMCEE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMCEE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMCEE_TOKEN.sub(_emcee_replace, text)
