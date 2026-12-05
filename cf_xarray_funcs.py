"""مولّد تلقائياً — مكتبة cf_xarray لـ APL.

مكتبة cf_xarray للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cf_xarray، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CF_XARRAY_FUNCS = {
    "كف_كساري_اكسيسور_CF_اكسيسور": "cf_xarray.accessor.CFAccessor",
    "كف_كساري_اكسيسور_CF_اكسيسور_أسقط": "cf_xarray.accessor.CFAccessor.drop",
    "كف_كساري_اكسيسور_CF_اكسيسور_أضف_كانونيكال_اتريبوتيس": "cf_xarray.accessor.CFAccessor.add_canonical_attributes",
    "كف_كساري_اكسيسور_CF_اكسيسور_جلب_اسوسياتيد_فاريابل_ناميس": "cf_xarray.accessor.CFAccessor.get_associated_variable_names",
    "كف_كساري_اكسيسور_CF_اكسيسور_جويس_كورد_اكسيس": "cf_xarray.accessor.CFAccessor.guess_coord_axis",
    "كف_كساري_اكسيسور_CF_اكسيسور_ديسكريب": "cf_xarray.accessor.CFAccessor.describe",
    "كف_كساري_اكسيسور_CF_اكسيسور_ديفيرينتيات": "cf_xarray.accessor.CFAccessor.differentiate",
    "كف_كساري_اكسيسور_CF_اكسيسور_رينام_ليك": "cf_xarray.accessor.CFAccessor.rename_like",
    "كف_كساري_اكسيسور_CF_اكسيسور_ستاك": "cf_xarray.accessor.CFAccessor.stack",
    "كف_كساري_اكسيسور_CF_اكسيسور_كورفيفيت": "cf_xarray.accessor.CFAccessor.curvefit",
    "كف_كساري_اكسيسور_CF_اكسيسور_مفاتيح": "cf_xarray.accessor.CFAccessor.keys",
    "كف_كساري_اكسيسور_CF_اكسيسور_يسين": "cf_xarray.accessor.CFAccessor.isin",
    "كف_كساري_اكسيسور_CF_بيانات_اري_اكسيسور": "cf_xarray.accessor.CFDataArrayAccessor",
    "كف_كساري_اكسيسور_CF_بيانات_اري_اكسيسور_يسين": "cf_xarray.accessor.CFDataArrayAccessor.isin",
    "كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور": "cf_xarray.accessor.CFDatasetAccessor",
    "كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_أضف_باوندس": "cf_xarray.accessor.CFDatasetAccessor.add_bounds",
    "كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_باوندس_إلى_فيرتيسيس": "cf_xarray.accessor.CFDatasetAccessor.bounds_to_vertices",
    "كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_جلب_باوندس": "cf_xarray.accessor.CFDatasetAccessor.get_bounds",
    "كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_جلب_باوندس_ديم_اسم": "cf_xarray.accessor.CFDatasetAccessor.get_bounds_dim_name",
    "كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_ديكود_فيرتيكال_كوردس": "cf_xarray.accessor.CFDatasetAccessor.decode_vertical_coords",
    "كف_كساري_اكسيسور_إنشاء_علم_قاموس": "cf_xarray.accessor.create_flag_dict",
    "كف_كساري_اكسيسور_ابلي_مابير": "cf_xarray.accessor.apply_mapper",
    "كف_كساري_اكسيسور_جريد_مابينج": "cf_xarray.accessor.GridMapping",
    "كف_كساري_اكسيسور_رتّب_ميب_هاشابل": "cf_xarray.accessor.sort_maybe_hashable",
    "كف_كساري_اكسيسور_علم_بارام": "cf_xarray.accessor.FlagParam",
    "كف_كساري_باراميتريك_اتموسفير_سليف": "cf_xarray.parametric.AtmosphereSleve",
    "كف_كساري_باراميتريك_اتموسفير_سليف_ديكود": "cf_xarray.parametric.AtmosphereSleve.decode",
    "كف_كساري_باراميتريك_اتموسفير_سليف_فروم_تيرمس": "cf_xarray.parametric.AtmosphereSleve.from_terms",
    "كف_كساري_باراميتريك_اتموسفير_سيجما": "cf_xarray.parametric.AtmosphereSigma",
    "كف_كساري_باراميتريك_اتموسفير_سيجما_ديكود": "cf_xarray.parametric.AtmosphereSigma.decode",
    "كف_كساري_باراميتريك_اتموسفير_سيجما_فروم_تيرمس": "cf_xarray.parametric.AtmosphereSigma.from_terms",
    "كف_كساري_باراميتريك_اتموسفير_لن_بريسور": "cf_xarray.parametric.AtmosphereLnPressure",
    "كف_كساري_باراميتريك_اتموسفير_لن_بريسور_ديكود": "cf_xarray.parametric.AtmosphereLnPressure.decode",
    "كف_كساري_باراميتريك_اتموسفير_لن_بريسور_فروم_تيرمس": "cf_xarray.parametric.AtmosphereLnPressure.from_terms",
    "كف_كساري_باراميتريك_اتموسفير_هيبريد_سيجما_بريسور": "cf_xarray.parametric.AtmosphereHybridSigmaPressure",
    "كف_كساري_باراميتريك_اتموسفير_هيبريد_سيجما_بريسور_ديكود": "cf_xarray.parametric.AtmosphereHybridSigmaPressure.decode",
    "كف_كساري_باراميتريك_اتموسفير_هيبريد_سيجما_بريسور_فروم_تيرمس": "cf_xarray.parametric.AtmosphereHybridSigmaPressure.from_terms",
    "كف_كساري_باراميتريك_اتموسفير_هيبريد_هيغت": "cf_xarray.parametric.AtmosphereHybridHeight",
    "كف_كساري_باراميتريك_اتموسفير_هيبريد_هيغت_ديكود": "cf_xarray.parametric.AtmosphereHybridHeight.decode",
    "كف_كساري_باراميتريك_اتموسفير_هيبريد_هيغت_فروم_تيرمس": "cf_xarray.parametric.AtmosphereHybridHeight.from_terms",
    "كف_كساري_باراميتريك_باراميتريك_فيرتيكال_كوردينات": "cf_xarray.parametric.ParametricVerticalCoordinate",
    "كف_كساري_باراميتريك_باراميتريك_فيرتيكال_كوردينات_ديكود": "cf_xarray.parametric.ParametricVerticalCoordinate.decode",
    "كف_كساري_باراميتريك_باراميتريك_فيرتيكال_كوردينات_فروم_تيرمس": "cf_xarray.parametric.ParametricVerticalCoordinate.from_terms",
    "كف_كساري_باراميتريك_جلب_تيرمس": "cf_xarray.parametric.get_terms",
    "كف_كساري_باراميتريك_وسين_S": "cf_xarray.parametric.OceanS",
    "كف_كساري_باراميتريك_وسين_SG_1": "cf_xarray.parametric.OceanSG1",
    "كف_كساري_باراميتريك_وسين_SG_1_ديكود": "cf_xarray.parametric.OceanSG1.decode",
    "كف_كساري_باراميتريك_وسين_SG_1_فروم_تيرمس": "cf_xarray.parametric.OceanSG1.from_terms",
    "كف_كساري_باراميتريك_وسين_SG_2": "cf_xarray.parametric.OceanSG2",
    "كف_كساري_باراميتريك_وسين_SG_2_ديكود": "cf_xarray.parametric.OceanSG2.decode",
    "كف_كساري_باراميتريك_وسين_SG_2_فروم_تيرمس": "cf_xarray.parametric.OceanSG2.from_terms",
    "كف_كساري_باراميتريك_وسين_S_ديكود": "cf_xarray.parametric.OceanS.decode",
    "كف_كساري_باراميتريك_وسين_S_فروم_تيرمس": "cf_xarray.parametric.OceanS.from_terms",
    "كف_كساري_باراميتريك_وسين_داوبل_سيجما": "cf_xarray.parametric.OceanDoubleSigma",
    "كف_كساري_باراميتريك_وسين_داوبل_سيجما_ديكود": "cf_xarray.parametric.OceanDoubleSigma.decode",
    "كف_كساري_باراميتريك_وسين_داوبل_سيجما_فروم_تيرمس": "cf_xarray.parametric.OceanDoubleSigma.from_terms",
    "كف_كساري_باراميتريك_وسين_سيجما": "cf_xarray.parametric.OceanSigma",
    "كف_كساري_باراميتريك_وسين_سيجما_Z": "cf_xarray.parametric.OceanSigmaZ",
    "كف_كساري_باراميتريك_وسين_سيجما_Z_ديكود": "cf_xarray.parametric.OceanSigmaZ.decode",
    "كف_كساري_باراميتريك_وسين_سيجما_Z_فروم_تيرمس": "cf_xarray.parametric.OceanSigmaZ.from_terms",
    "كف_كساري_باراميتريك_وسين_سيجما_ديكود": "cf_xarray.parametric.OceanSigma.decode",
    "كف_كساري_باراميتريك_وسين_سيجما_فروم_تيرمس": "cf_xarray.parametric.OceanSigma.from_terms",
    "كف_كساري_جراوبيرس_علم_جراوبير": "cf_xarray.groupers.FlagGrouper",
    "كف_كساري_جراوبيرس_علم_جراوبير_ريسيت": "cf_xarray.groupers.FlagGrouper.reset",
    "كف_كساري_جراوبيرس_علم_جراوبير_فاكتوريز": "cf_xarray.groupers.FlagGrouper.factorize",
    "كف_كساري_جيوميتري_أسطر_إلى_كف": "cf_xarray.geometry.lines_to_cf",
    "كف_كساري_جيوميتري_بوليجونس_إلى_كف": "cf_xarray.geometry.polygons_to_cf",
    "كف_كساري_جيوميتري_بوينتس_إلى_كف": "cf_xarray.geometry.points_to_cf",
    "كف_كساري_جيوميتري_جيوميتري_ناميس": "cf_xarray.geometry.GeometryNames",
    "كف_كساري_جيوميتري_جيوميتري_ناميس_كوردس": "cf_xarray.geometry.GeometryNames.coords",
    "كف_كساري_جيوميتري_ديكود_جيوميتريس": "cf_xarray.geometry.decode_geometries",
    "كف_كساري_جيوميتري_ريشاب_فريد_جيوميتريس": "cf_xarray.geometry.reshape_unique_geometries",
    "كف_كساري_جيوميتري_شابيلي_إلى_كف": "cf_xarray.geometry.shapely_to_cf",
    "كف_كساري_جيوميتري_كف_إلى_أسطر": "cf_xarray.geometry.cf_to_lines",
    "كف_كساري_جيوميتري_كف_إلى_بوليجونس": "cf_xarray.geometry.cf_to_polygons",
    "كف_كساري_جيوميتري_كف_إلى_بوينتس": "cf_xarray.geometry.cf_to_points",
    "كف_كساري_جيوميتري_كف_إلى_شابيلي": "cf_xarray.geometry.cf_to_shapely",
    "كف_كساري_جيوميتري_ينكود_جيوميتريس": "cf_xarray.geometry.encode_geometries",
    "كف_كساري_خيارات_ضبط_خيارات": "cf_xarray.options.set_options",
    "كف_كساري_سجريد_بارس_اكسيس": "cf_xarray.sgrid.parse_axes",
    "كف_كساري_سجريد_جلب_توبولوجي_كوردس": "cf_xarray.sgrid.get_topology_coords",
    "كف_كساري_فورماتينج_جد_ضبط_بيتس": "cf_xarray.formatting.find_set_bits",
    "كف_كساري_فورماتينج_ماك_نص_سيكتيون": "cf_xarray.formatting.make_text_section",
    "كف_كساري_كودينج_ديكود_كومبريس_إلى_مولتي_فهرس": "cf_xarray.coding.decode_compress_to_multi_index",
    "كف_كساري_كودينج_ينكود_مولتي_فهرس_اس_كومبريس": "cf_xarray.coding.encode_multi_index_as_compress",
    "كف_كساري_هيلبيرس_باوندس_إلى_فيرتيسيس": "cf_xarray.helpers.bounds_to_vertices",
    "كف_كساري_هيلبيرس_فيرتيسيس_إلى_باوندس": "cf_xarray.helpers.vertices_to_bounds",
    "كف_كساري_وتيلس_بارس_كف_ستاندارد_اسم_تابل": "cf_xarray.utils.parse_cf_standard_name_table",
    "كف_كساري_وتيلس_جد_ستاك_ليفيل": "cf_xarray.utils.find_stack_level",
    "كف_كساري_وتيلس_دائماً_يتيرابل": "cf_xarray.utils.always_iterable",
    "كف_كساري_وتيلس_يميت_وسير_ليفيل_وارنينج": "cf_xarray.utils.emit_user_level_warning",
    "كف_كساري_وتيلس_ينفيرت_مابينجس": "cf_xarray.utils.invert_mappings",
    "كف_كساري_وجريد_جلب_ميش_فاريابليس": "cf_xarray.ugrid.get_mesh_variables",
}

CF_XARRAY_CONSTS = {
    "كف_كساري_جيوميتري_TYPE_تشيكينج": "cf_xarray.geometry.TYPE_CHECKING",
    "كف_كساري_جيوميتري_جيوميتري_كونتينير_NAME": "cf_xarray.geometry.GEOMETRY_CONTAINER_NAME",
    "كف_كساري_جيوميتري_فيتوريس_DIM_NAME": "cf_xarray.geometry.FEATURES_DIM_NAME",
    "كف_كساري_فورماتينج_STAR": "cf_xarray.formatting.STAR",
    "كف_كساري_فورماتينج_TAB": "cf_xarray.formatting.TAB",
}

IMPORT_MODULES = ['cf_xarray', 'cf_xarray.accessor', 'cf_xarray.coding', 'cf_xarray.formatting', 'cf_xarray.geometry', 'cf_xarray.groupers', 'cf_xarray.helpers', 'cf_xarray.options', 'cf_xarray.parametric', 'cf_xarray.sgrid', 'cf_xarray.ugrid', 'cf_xarray.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cf_xarray)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CF_XARRAY_HELP = [
    "# cf_xarray - مكتبة cf_xarray للغة APL",
]

_CF_XARRAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cf_xarray_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CF_XARRAY_CONSTS:
        return CF_XARRAY_CONSTS[word]
    if word in CF_XARRAY_FUNCS:
        return CF_XARRAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CF_XARRAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CF_XARRAY_TOKEN.sub(_cf_xarray_replace, text)
