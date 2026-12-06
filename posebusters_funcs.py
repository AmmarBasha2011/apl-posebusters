"""مولّد تلقائياً — مكتبة posebusters لـ APL.

مكتبة posebusters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية posebusters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POSEBUSTERS_FUNCS = {
    "بوسيبوستيرس_بوسيبوستيرس_بوس_بوستيرس": "posebusters.posebusters.PoseBusters",
    "بوسيبوستيرس_بوسيبوستيرس_بوس_بوستيرس_بوست": "posebusters.posebusters.PoseBusters.bust",
    "بوسيبوستيرس_بوسيبوستيرس_بوس_بوستيرس_بوست_تابل": "posebusters.posebusters.PoseBusters.bust_table",
    "بوسيبوستيرس_تولس_إحصاءات_اب": "posebusters.tools.stats.ape",
    "بوسيبوستيرس_تولس_إحصاءات_اي": "posebusters.tools.stats.ae",
    "بوسيبوستيرس_تولس_إحصاءات_ب": "posebusters.tools.stats.bpe",
    "بوسيبوستيرس_تولس_إحصاءات_باب": "posebusters.tools.stats.bape",
    "بوسيبوستيرس_تولس_إحصاءات_باي": "posebusters.tools.stats.bae",
    "بوسيبوستيرس_تولس_إحصاءات_بي": "posebusters.tools.stats.pe",
    "بوسيبوستيرس_تولس_بروتين_جلب_اتوم_نوع_ماسك": "posebusters.tools.protein.get_atom_type_mask",
    "بوسيبوستيرس_تولس_تسجيل_كابتور_لوجير": "posebusters.tools.logging.CaptureLogger",
    "بوسيبوستيرس_تولس_تسجيل_كابتور_لوجير_ريليس": "posebusters.tools.logging.CaptureLogger.release",
    "بوسيبوستيرس_تولس_تسجيل_كابتور_لوجير_هاندل": "posebusters.tools.logging.CaptureLogger.handle",
    "بوسيبوستيرس_تولس_تسجيل_كابتور_لوجير_يميت": "posebusters.tools.logging.CaptureLogger.emit",
    "بوسيبوستيرس_تولس_فورماتينج_إنشاء_شورت_اوتبوت": "posebusters.tools.formatting.create_short_output",
    "بوسيبوستيرس_تولس_فورماتينج_إنشاء_لونج_اوتبوت": "posebusters.tools.formatting.create_long_output",
    "بوسيبوستيرس_تولس_لودينج_جلب_نوم_مولس": "posebusters.tools.loading.get_num_mols",
    "بوسيبوستيرس_تولس_لودينج_ساف_حمّل_مول": "posebusters.tools.loading.safe_load_mol",
    "بوسيبوستيرس_تولس_لودينج_ساف_سوبلي_مولس": "posebusters.tools.loading.safe_supply_mols",
    "بوسيبوستيرس_تولس_موليكوليس_أضف_ستيريو_هيدروجينس": "posebusters.tools.molecules.add_stereo_hydrogens",
    "بوسيبوستيرس_تولس_موليكوليس_أضف_هيدروجينس_ويث_وف_بوسيتيونس": "posebusters.tools.molecules.add_hydrogens_with_uff_positions",
    "بوسيبوستيرس_تولس_موليكوليس_احذف_اتومس": "posebusters.tools.molecules.delete_atoms",
    "بوسيبوستيرس_تولس_موليكوليس_احذف_كل_تشارجيس_اند_هيدروجينس": "posebusters.tools.molecules.remove_all_charges_and_hydrogens",
    "بوسيبوستيرس_تولس_موليكوليس_احذف_يسوتوبيك_معلومات": "posebusters.tools.molecules.remove_isotopic_info",
    "بوسيبوستيرس_تولس_موليكوليس_انسخ_بوس_إلى_تيمبلات_مول": "posebusters.tools.molecules.copy_pos_to_template_mol",
    "بوسيبوستيرس_تولس_موليكوليس_جلب_هبوند_اكسيبتورس": "posebusters.tools.molecules.get_hbond_acceptors",
    "بوسيبوستيرس_تولس_موليكوليس_جلب_هبوند_دونورس": "posebusters.tools.molecules.get_hbond_donors",
    "بوسيبوستيرس_تولس_موليكوليس_عدد_راديكالس": "posebusters.tools.molecules.count_radicals",
    "بوسيبوستيرس_تولس_موليكوليس_نيوتراليز_اتومس": "posebusters.tools.molecules.neutralize_atoms",
    "بوسيبوستيرس_تولس_موليكوليس_هيدرات_راديكالس": "posebusters.tools.molecules.hydrate_radicals",
    "بوسيبوستيرس_تولس_موليكوليس_وبتيميز_بوسيتيونس": "posebusters.tools.molecules.optimize_positions",
    "بوسيبوستيرس_تولس_موليكوليس_وبتيميز_هيدروجين_بوسيتيونس": "posebusters.tools.molecules.optimize_hydrogen_positions",
    "بوسيبوستيرس_تولس_ينتشي_جلب_ينتشي": "posebusters.tools.inchi.get_inchi",
    "بوسيبوستيرس_تولس_ينتشي_ستاندارديز_اند_جلب_ينتشي": "posebusters.tools.inchi.standardize_and_get_inchi",
    "بوسيبوستيرس_تولس_ينتشي_قسّم_ينتشي": "posebusters.tools.inchi.split_inchi",
    "بوسيبوستيرس_تولس_ينتشي_هل_فاليد_ينتشي": "posebusters.tools.inchi.is_valid_inchi",
    "بوسيبوستيرس_داتاسيتس_حمّل_داتاسيتس_فاور_دوكس": "posebusters.datasets.load_datasets.four_docks",
    "بوسيبوستيرس_داتاسيتس_حمّل_داتاسيتس_فاور_ريدوكس": "posebusters.datasets.load_datasets.four_redocks",
    "بوسيبوستيرس_داتاسيتس_حمّل_داتاسيتس_فاور_مولس": "posebusters.datasets.load_datasets.four_mols",
    "بوسيبوستيرس_كلي_بوست": "posebusters.cli.bust",
    "بوسيبوستيرس_كلي_مين": "posebusters.cli.main",
    "بوسيبوستيرس_مودوليس_ديستانك_جيوميتري_تشيك_جيوميتري": "posebusters.modules.distance_geometry.check_geometry",
    "بوسيبوستيرس_مودوليس_ديستانك_جيوميتري_سيميتريز_كونجوجاتيد_تيرمينال_بوندس": "posebusters.modules.distance_geometry.symmetrize_conjugated_terminal_bonds",
    "بوسيبوستيرس_مودوليس_رمسد_تشيك_رمسد": "posebusters.modules.rmsd.check_rmsd",
    "بوسيبوستيرس_مودوليس_رمسد_جلب_سينترويد": "posebusters.modules.rmsd.get_centroid",
    "بوسيبوستيرس_مودوليس_رمسد_روبوست_رمسد": "posebusters.modules.rmsd.robust_rmsd",
    "بوسيبوستيرس_مودوليس_رمسد_ينتيرسينترويد": "posebusters.modules.rmsd.intercentroid",
    "بوسيبوستيرس_مودوليس_سانيتي_تشيك_تشيميستري": "posebusters.modules.sanity.check_chemistry",
    "بوسيبوستيرس_مودوليس_سانيتي_تشيك_تشيميستري_وسينج_ردكيت": "posebusters.modules.sanity.check_chemistry_using_rdkit",
    "بوسيبوستيرس_مودوليس_سانيتي_تشيك_تشيميستري_وسينج_ينتشي": "posebusters.modules.sanity.check_chemistry_using_inchi",
    "بوسيبوستيرس_مودوليس_سانيتي_تشيك_راديكالس": "posebusters.modules.sanity.check_radicals",
    "بوسيبوستيرس_مودوليس_سانيتي_تشيك_كل_اتومس_كونيكتيد": "posebusters.modules.sanity.check_all_atoms_connected",
    "بوسيبوستيرس_مودوليس_سوكوس_تشيك_سوكوس": "posebusters.modules.sucos.check_sucos",
    "بوسيبوستيرس_مودوليس_سوكوس_جلب_سوكوس_سكور": "posebusters.modules.sucos.get_sucos_score",
    "بوسيبوستيرس_مودوليس_سوكوس_جلب_فيتور_طبّق_سكور": "posebusters.modules.sucos.get_feature_map_score",
    "بوسيبوستيرس_مودوليس_سوكوس_هاندل_هيدروجينس": "posebusters.modules.sucos.handle_hydrogens",
    "بوسيبوستيرس_مودوليس_فلاتنيس_تشيك_فلاتنيس": "posebusters.modules.flatness.check_flatness",
    "بوسيبوستيرس_مودوليس_فولوم_وفيرلاب_تشيك_فولوم_وفيرلاب": "posebusters.modules.volume_overlap.check_volume_overlap",
    "بوسيبوستيرس_مودوليس_لودينج_تشيك_لودينج": "posebusters.modules.loading.check_loading",
    "بوسيبوستيرس_مودوليس_يدينتيتي_تشيك_يدينتيتي": "posebusters.modules.identity.check_identity",
    "بوسيبوستيرس_مودوليس_ينتيرموليكولار_ديستانك_تشيك_ينتيرموليكولار_ديستانك": "posebusters.modules.intermolecular_distance.check_intermolecular_distance",
    "بوسيبوستيرس_مودوليس_ينيرجي_راتيو_تشيك_ينيرجي_راتيو": "posebusters.modules.energy_ratio.check_energy_ratio",
    "بوسيبوستيرس_مودوليس_ينيرجي_راتيو_جديد_كونفورماتيون": "posebusters.modules.energy_ratio.new_conformation",
    "بوسيبوستيرس_مودوليس_ينيرجي_راتيو_جلب_كونف_ينيرجي": "posebusters.modules.energy_ratio.get_conf_energy",
    "بوسيبوستيرس_مودوليس_ينيرجي_راتيو_جلب_متوسط_ينيرجي": "posebusters.modules.energy_ratio.get_average_energy",
}

POSEBUSTERS_CONSTS = {
}

IMPORT_MODULES = ['posebusters', 'posebusters.cli', 'posebusters.datasets.load_datasets', 'posebusters.modules.distance_geometry', 'posebusters.modules.energy_ratio', 'posebusters.modules.flatness', 'posebusters.modules.identity', 'posebusters.modules.intermolecular_distance', 'posebusters.modules.loading', 'posebusters.modules.rmsd', 'posebusters.modules.sanity', 'posebusters.modules.sucos', 'posebusters.modules.volume_overlap', 'posebusters.posebusters', 'posebusters.tools.formatting', 'posebusters.tools.inchi', 'posebusters.tools.loading', 'posebusters.tools.logging', 'posebusters.tools.molecules', 'posebusters.tools.protein', 'posebusters.tools.stats']
IMPORT_CHECK = r"(?<![\w.])(?:posebusters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POSEBUSTERS_HELP = [
    "# posebusters - مكتبة posebusters للغة APL",
]

_POSEBUSTERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _posebusters_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POSEBUSTERS_CONSTS:
        return POSEBUSTERS_CONSTS[word]
    if word in POSEBUSTERS_FUNCS:
        return POSEBUSTERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POSEBUSTERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POSEBUSTERS_TOKEN.sub(_posebusters_replace, text)
