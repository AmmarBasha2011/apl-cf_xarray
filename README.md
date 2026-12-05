# مكتبة cf_xarray للغة APL

مكتبة cf_xarray للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cf_xarray`.

## التثبيت

```
عمار مكتبة تحميل cf_xarray
```

أو من داخل مشروعك:

```apl
استورد cf_xarray
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cf_xarray`، فلازم تكون متسطبة:

```
pip install cf_xarray
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 93، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كف_كساري_اكسيسور_CF_اكسيسور` | `cf_xarray.accessor.CFAccessor` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_أسقط` | `cf_xarray.accessor.CFAccessor.drop` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_أضف_كانونيكال_اتريبوتيس` | `cf_xarray.accessor.CFAccessor.add_canonical_attributes` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_جلب_اسوسياتيد_فاريابل_ناميس` | `cf_xarray.accessor.CFAccessor.get_associated_variable_names` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_جويس_كورد_اكسيس` | `cf_xarray.accessor.CFAccessor.guess_coord_axis` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_ديسكريب` | `cf_xarray.accessor.CFAccessor.describe` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_ديفيرينتيات` | `cf_xarray.accessor.CFAccessor.differentiate` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_رينام_ليك` | `cf_xarray.accessor.CFAccessor.rename_like` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_ستاك` | `cf_xarray.accessor.CFAccessor.stack` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_كورفيفيت` | `cf_xarray.accessor.CFAccessor.curvefit` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_مفاتيح` | `cf_xarray.accessor.CFAccessor.keys` | دالة |
| `كف_كساري_اكسيسور_CF_اكسيسور_يسين` | `cf_xarray.accessor.CFAccessor.isin` | دالة |
| `كف_كساري_اكسيسور_CF_بيانات_اري_اكسيسور` | `cf_xarray.accessor.CFDataArrayAccessor` | دالة |
| `كف_كساري_اكسيسور_CF_بيانات_اري_اكسيسور_يسين` | `cf_xarray.accessor.CFDataArrayAccessor.isin` | دالة |
| `كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور` | `cf_xarray.accessor.CFDatasetAccessor` | دالة |
| `كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_أضف_باوندس` | `cf_xarray.accessor.CFDatasetAccessor.add_bounds` | دالة |
| `كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_باوندس_إلى_فيرتيسيس` | `cf_xarray.accessor.CFDatasetAccessor.bounds_to_vertices` | دالة |
| `كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_جلب_باوندس` | `cf_xarray.accessor.CFDatasetAccessor.get_bounds` | دالة |
| `كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_جلب_باوندس_ديم_اسم` | `cf_xarray.accessor.CFDatasetAccessor.get_bounds_dim_name` | دالة |
| `كف_كساري_اكسيسور_CF_داتاسيت_اكسيسور_ديكود_فيرتيكال_كوردس` | `cf_xarray.accessor.CFDatasetAccessor.decode_vertical_coords` | دالة |
| `كف_كساري_اكسيسور_إنشاء_علم_قاموس` | `cf_xarray.accessor.create_flag_dict` | دالة |
| `كف_كساري_اكسيسور_ابلي_مابير` | `cf_xarray.accessor.apply_mapper` | دالة |
| `كف_كساري_اكسيسور_جريد_مابينج` | `cf_xarray.accessor.GridMapping` | دالة |
| `كف_كساري_اكسيسور_رتّب_ميب_هاشابل` | `cf_xarray.accessor.sort_maybe_hashable` | دالة |
| `كف_كساري_اكسيسور_علم_بارام` | `cf_xarray.accessor.FlagParam` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_سليف` | `cf_xarray.parametric.AtmosphereSleve` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_سليف_ديكود` | `cf_xarray.parametric.AtmosphereSleve.decode` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_سليف_فروم_تيرمس` | `cf_xarray.parametric.AtmosphereSleve.from_terms` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_سيجما` | `cf_xarray.parametric.AtmosphereSigma` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_سيجما_ديكود` | `cf_xarray.parametric.AtmosphereSigma.decode` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_سيجما_فروم_تيرمس` | `cf_xarray.parametric.AtmosphereSigma.from_terms` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_لن_بريسور` | `cf_xarray.parametric.AtmosphereLnPressure` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_لن_بريسور_ديكود` | `cf_xarray.parametric.AtmosphereLnPressure.decode` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_لن_بريسور_فروم_تيرمس` | `cf_xarray.parametric.AtmosphereLnPressure.from_terms` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_هيبريد_سيجما_بريسور` | `cf_xarray.parametric.AtmosphereHybridSigmaPressure` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_هيبريد_سيجما_بريسور_ديكود` | `cf_xarray.parametric.AtmosphereHybridSigmaPressure.decode` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_هيبريد_سيجما_بريسور_فروم_تيرمس` | `cf_xarray.parametric.AtmosphereHybridSigmaPressure.from_terms` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_هيبريد_هيغت` | `cf_xarray.parametric.AtmosphereHybridHeight` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_هيبريد_هيغت_ديكود` | `cf_xarray.parametric.AtmosphereHybridHeight.decode` | دالة |
| `كف_كساري_باراميتريك_اتموسفير_هيبريد_هيغت_فروم_تيرمس` | `cf_xarray.parametric.AtmosphereHybridHeight.from_terms` | دالة |
| `كف_كساري_باراميتريك_باراميتريك_فيرتيكال_كوردينات` | `cf_xarray.parametric.ParametricVerticalCoordinate` | دالة |
| `كف_كساري_باراميتريك_باراميتريك_فيرتيكال_كوردينات_ديكود` | `cf_xarray.parametric.ParametricVerticalCoordinate.decode` | دالة |
| `كف_كساري_باراميتريك_باراميتريك_فيرتيكال_كوردينات_فروم_تيرمس` | `cf_xarray.parametric.ParametricVerticalCoordinate.from_terms` | دالة |
| `كف_كساري_باراميتريك_جلب_تيرمس` | `cf_xarray.parametric.get_terms` | دالة |
| `كف_كساري_باراميتريك_وسين_S` | `cf_xarray.parametric.OceanS` | دالة |
| `كف_كساري_باراميتريك_وسين_SG_1` | `cf_xarray.parametric.OceanSG1` | دالة |
| `كف_كساري_باراميتريك_وسين_SG_1_ديكود` | `cf_xarray.parametric.OceanSG1.decode` | دالة |
| `كف_كساري_باراميتريك_وسين_SG_1_فروم_تيرمس` | `cf_xarray.parametric.OceanSG1.from_terms` | دالة |
| `كف_كساري_باراميتريك_وسين_SG_2` | `cf_xarray.parametric.OceanSG2` | دالة |
| `كف_كساري_باراميتريك_وسين_SG_2_ديكود` | `cf_xarray.parametric.OceanSG2.decode` | دالة |
| `كف_كساري_باراميتريك_وسين_SG_2_فروم_تيرمس` | `cf_xarray.parametric.OceanSG2.from_terms` | دالة |
| `كف_كساري_باراميتريك_وسين_S_ديكود` | `cf_xarray.parametric.OceanS.decode` | دالة |
| `كف_كساري_باراميتريك_وسين_S_فروم_تيرمس` | `cf_xarray.parametric.OceanS.from_terms` | دالة |
| `كف_كساري_باراميتريك_وسين_داوبل_سيجما` | `cf_xarray.parametric.OceanDoubleSigma` | دالة |
| `كف_كساري_باراميتريك_وسين_داوبل_سيجما_ديكود` | `cf_xarray.parametric.OceanDoubleSigma.decode` | دالة |
| `كف_كساري_باراميتريك_وسين_داوبل_سيجما_فروم_تيرمس` | `cf_xarray.parametric.OceanDoubleSigma.from_terms` | دالة |
| `كف_كساري_باراميتريك_وسين_سيجما` | `cf_xarray.parametric.OceanSigma` | دالة |
| `كف_كساري_باراميتريك_وسين_سيجما_Z` | `cf_xarray.parametric.OceanSigmaZ` | دالة |
| `كف_كساري_باراميتريك_وسين_سيجما_Z_ديكود` | `cf_xarray.parametric.OceanSigmaZ.decode` | دالة |
| `كف_كساري_باراميتريك_وسين_سيجما_Z_فروم_تيرمس` | `cf_xarray.parametric.OceanSigmaZ.from_terms` | دالة |
| `كف_كساري_باراميتريك_وسين_سيجما_ديكود` | `cf_xarray.parametric.OceanSigma.decode` | دالة |
| `كف_كساري_باراميتريك_وسين_سيجما_فروم_تيرمس` | `cf_xarray.parametric.OceanSigma.from_terms` | دالة |
| `كف_كساري_جراوبيرس_علم_جراوبير` | `cf_xarray.groupers.FlagGrouper` | دالة |
| `كف_كساري_جراوبيرس_علم_جراوبير_ريسيت` | `cf_xarray.groupers.FlagGrouper.reset` | دالة |
| `كف_كساري_جراوبيرس_علم_جراوبير_فاكتوريز` | `cf_xarray.groupers.FlagGrouper.factorize` | دالة |
| `كف_كساري_جيوميتري_أسطر_إلى_كف` | `cf_xarray.geometry.lines_to_cf` | دالة |
| `كف_كساري_جيوميتري_بوليجونس_إلى_كف` | `cf_xarray.geometry.polygons_to_cf` | دالة |
| `كف_كساري_جيوميتري_بوينتس_إلى_كف` | `cf_xarray.geometry.points_to_cf` | دالة |
| `كف_كساري_جيوميتري_جيوميتري_ناميس` | `cf_xarray.geometry.GeometryNames` | دالة |
| `كف_كساري_جيوميتري_جيوميتري_ناميس_كوردس` | `cf_xarray.geometry.GeometryNames.coords` | دالة |
| `كف_كساري_جيوميتري_ديكود_جيوميتريس` | `cf_xarray.geometry.decode_geometries` | دالة |
| `كف_كساري_جيوميتري_ريشاب_فريد_جيوميتريس` | `cf_xarray.geometry.reshape_unique_geometries` | دالة |
| `كف_كساري_جيوميتري_شابيلي_إلى_كف` | `cf_xarray.geometry.shapely_to_cf` | دالة |
| `كف_كساري_جيوميتري_كف_إلى_أسطر` | `cf_xarray.geometry.cf_to_lines` | دالة |
| `كف_كساري_جيوميتري_كف_إلى_بوليجونس` | `cf_xarray.geometry.cf_to_polygons` | دالة |
| `كف_كساري_جيوميتري_كف_إلى_بوينتس` | `cf_xarray.geometry.cf_to_points` | دالة |
| `كف_كساري_جيوميتري_كف_إلى_شابيلي` | `cf_xarray.geometry.cf_to_shapely` | دالة |
| `كف_كساري_جيوميتري_ينكود_جيوميتريس` | `cf_xarray.geometry.encode_geometries` | دالة |
| `كف_كساري_خيارات_ضبط_خيارات` | `cf_xarray.options.set_options` | دالة |
| `كف_كساري_سجريد_بارس_اكسيس` | `cf_xarray.sgrid.parse_axes` | دالة |
| `كف_كساري_سجريد_جلب_توبولوجي_كوردس` | `cf_xarray.sgrid.get_topology_coords` | دالة |
| `كف_كساري_فورماتينج_جد_ضبط_بيتس` | `cf_xarray.formatting.find_set_bits` | دالة |
| `كف_كساري_فورماتينج_ماك_نص_سيكتيون` | `cf_xarray.formatting.make_text_section` | دالة |
| `كف_كساري_كودينج_ديكود_كومبريس_إلى_مولتي_فهرس` | `cf_xarray.coding.decode_compress_to_multi_index` | دالة |
| `كف_كساري_كودينج_ينكود_مولتي_فهرس_اس_كومبريس` | `cf_xarray.coding.encode_multi_index_as_compress` | دالة |
| `كف_كساري_هيلبيرس_باوندس_إلى_فيرتيسيس` | `cf_xarray.helpers.bounds_to_vertices` | دالة |
| `كف_كساري_هيلبيرس_فيرتيسيس_إلى_باوندس` | `cf_xarray.helpers.vertices_to_bounds` | دالة |
| `كف_كساري_وتيلس_بارس_كف_ستاندارد_اسم_تابل` | `cf_xarray.utils.parse_cf_standard_name_table` | دالة |
| `كف_كساري_وتيلس_جد_ستاك_ليفيل` | `cf_xarray.utils.find_stack_level` | دالة |
| `كف_كساري_وتيلس_دائماً_يتيرابل` | `cf_xarray.utils.always_iterable` | دالة |
| `كف_كساري_وتيلس_يميت_وسير_ليفيل_وارنينج` | `cf_xarray.utils.emit_user_level_warning` | دالة |
| `كف_كساري_وتيلس_ينفيرت_مابينجس` | `cf_xarray.utils.invert_mappings` | دالة |
| `كف_كساري_وجريد_جلب_ميش_فاريابليس` | `cf_xarray.ugrid.get_mesh_variables` | دالة |
| `كف_كساري_جيوميتري_TYPE_تشيكينج` | `cf_xarray.geometry.TYPE_CHECKING` | ثابت |
| `كف_كساري_جيوميتري_جيوميتري_كونتينير_NAME` | `cf_xarray.geometry.GEOMETRY_CONTAINER_NAME` | ثابت |
| `كف_كساري_جيوميتري_فيتوريس_DIM_NAME` | `cf_xarray.geometry.FEATURES_DIM_NAME` | ثابت |
| `كف_كساري_فورماتينج_STAR` | `cf_xarray.formatting.STAR` | ثابت |
| `كف_كساري_فورماتينج_TAB` | `cf_xarray.formatting.TAB` | ثابت |
