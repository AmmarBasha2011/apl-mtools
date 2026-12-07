"""مولّد تلقائياً — مكتبة mtools لـ APL.

مكتبة mtools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mtools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MTOOLS_FUNCS = {
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_أساس_بلوت_نوع": "mtools.mplotqueries.plottypes.base_type.BasePlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_أساس_بلوت_نوع_أضف_سطر": "mtools.mplotqueries.plottypes.base_type.BasePlotType.add_line",
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_أساس_بلوت_نوع_اكسيبت_سطر": "mtools.mplotqueries.plottypes.base_type.BasePlotType.accept_line",
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_أساس_بلوت_نوع_بلوت": "mtools.mplotqueries.plottypes.base_type.BasePlotType.plot",
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_أساس_بلوت_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.base_type.BasePlotType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_أساس_بلوت_نوع_جمّع": "mtools.mplotqueries.plottypes.base_type.BasePlotType.group",
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_أساس_بلوت_نوع_كليكيد": "mtools.mplotqueries.plottypes.base_type.BasePlotType.clicked",
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_أساس_بلوت_نوع_كولور_طبّق": "mtools.mplotqueries.plottypes.base_type.BasePlotType.color_map",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_N_سكانيد_N_بلوت_نوع": "mtools.mplotqueries.plottypes.scatter_type.NScannedNPlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_N_سكانيد_N_بلوت_نوع_اكسيبت_سطر": "mtools.mplotqueries.plottypes.scatter_type.NScannedNPlotType.accept_line",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_N_سكانيد_N_بلوت_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.scatter_type.NScannedNPlotType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_دوراتيون_سطر_نوع": "mtools.mplotqueries.plottypes.scatter_type.DurationLineType",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_دوراتيون_سطر_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.scatter_type.DurationLineType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_دوراتيون_سطر_نوع_كليكيد": "mtools.mplotqueries.plottypes.scatter_type.DurationLineType.clicked",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_دوكس_يكسامينيد_بلوت_نوع": "mtools.mplotqueries.plottypes.scatter_type.DocsExaminedPlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_دوكس_يكسامينيد_بلوت_نوع_اكسيبت_سطر": "mtools.mplotqueries.plottypes.scatter_type.DocsExaminedPlotType.accept_line",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_دوكس_يكسامينيد_بلوت_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.scatter_type.DocsExaminedPlotType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_سكاتير_بلوت_نوع": "mtools.mplotqueries.plottypes.scatter_type.ScatterPlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_سكاتير_بلوت_نوع_اكسيبت_سطر": "mtools.mplotqueries.plottypes.scatter_type.ScatterPlotType.accept_line",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_سكاتير_بلوت_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.scatter_type.ScatterPlotType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_سكاتير_نوع_سكاتير_بلوت_نوع_كليكيد": "mtools.mplotqueries.plottypes.scatter_type.ScatterPlotType.clicked",
    "متولس_مبلوتكويريس_بلوتيبيس_كونتشورن_نوع_كونيكتيون_تشورن_بلوت_نوع": "mtools.mplotqueries.plottypes.connchurn_type.ConnectionChurnPlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_كونتشورن_نوع_كونيكتيون_تشورن_بلوت_نوع_اكسيبت_سطر": "mtools.mplotqueries.plottypes.connchurn_type.ConnectionChurnPlotType.accept_line",
    "متولس_مبلوتكويريس_بلوتيبيس_كونتشورن_نوع_كونيكتيون_تشورن_بلوت_نوع_بلوت": "mtools.mplotqueries.plottypes.connchurn_type.ConnectionChurnPlotType.plot",
    "متولس_مبلوتكويريس_بلوتيبيس_كونتشورن_نوع_كونيكتيون_تشورن_بلوت_نوع_بلوت_إجمالي_كونس": "mtools.mplotqueries.plottypes.connchurn_type.ConnectionChurnPlotType.plot_total_conns",
    "متولس_مبلوتكويريس_بلوتيبيس_كونتشورن_نوع_كونيكتيون_تشورن_بلوت_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.connchurn_type.ConnectionChurnPlotType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_كونتشورن_نوع_كونيكتيون_تشورن_بلوت_نوع_كليكيد": "mtools.mplotqueries.plottypes.connchurn_type.ConnectionChurnPlotType.clicked",
    "متولس_مبلوتكويريس_بلوتيبيس_كونتشورن_نوع_كونيكتيون_تشورن_بلوت_نوع_كولور_طبّق": "mtools.mplotqueries.plottypes.connchurn_type.ConnectionChurnPlotType.color_map",
    "متولس_مبلوتكويريس_بلوتيبيس_كونتشورن_نوع_وبينيد_كلوسيد": "mtools.mplotqueries.plottypes.connchurn_type.opened_closed",
    "متولس_مبلوتكويريس_بلوتيبيس_مدى_نوع_مدى_بلوت_نوع": "mtools.mplotqueries.plottypes.range_type.RangePlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_مدى_نوع_مدى_بلوت_نوع_اكسيبت_سطر": "mtools.mplotqueries.plottypes.range_type.RangePlotType.accept_line",
    "متولس_مبلوتكويريس_بلوتيبيس_مدى_نوع_مدى_بلوت_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.range_type.RangePlotType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_مدى_نوع_مدى_بلوت_نوع_سجل_2_كود": "mtools.mplotqueries.plottypes.range_type.RangePlotType.log2code",
    "متولس_مبلوتكويريس_بلوتيبيس_مدى_نوع_مدى_بلوت_نوع_كليكيد": "mtools.mplotqueries.plottypes.range_type.RangePlotType.clicked",
    "متولس_مبلوتكويريس_بلوتيبيس_هيستوجرام_نوع_هيستوجرام_بلوت_نوع": "mtools.mplotqueries.plottypes.histogram_type.HistogramPlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_هيستوجرام_نوع_هيستوجرام_بلوت_نوع_اكسيبت_سطر": "mtools.mplotqueries.plottypes.histogram_type.HistogramPlotType.accept_line",
    "متولس_مبلوتكويريس_بلوتيبيس_هيستوجرام_نوع_هيستوجرام_بلوت_نوع_بلوت": "mtools.mplotqueries.plottypes.histogram_type.HistogramPlotType.plot",
    "متولس_مبلوتكويريس_بلوتيبيس_هيستوجرام_نوع_هيستوجرام_بلوت_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.histogram_type.HistogramPlotType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_هيستوجرام_نوع_هيستوجرام_بلوت_نوع_سجل_2_كود": "mtools.mplotqueries.plottypes.histogram_type.HistogramPlotType.log2code",
    "متولس_مبلوتكويريس_بلوتيبيس_هيستوجرام_نوع_هيستوجرام_بلوت_نوع_كليكيد": "mtools.mplotqueries.plottypes.histogram_type.HistogramPlotType.clicked",
    "متولس_مبلوتكويريس_بلوتيبيس_يفينت_نوع_RS_حالة_بلوت_نوع": "mtools.mplotqueries.plottypes.event_type.RSStatePlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_يفينت_نوع_RS_حالة_بلوت_نوع_اكسيبت_سطر": "mtools.mplotqueries.plottypes.event_type.RSStatePlotType.accept_line",
    "متولس_مبلوتكويريس_بلوتيبيس_يفينت_نوع_RS_حالة_بلوت_نوع_جمّع_حسب": "mtools.mplotqueries.plottypes.event_type.RSStatePlotType.group_by",
    "متولس_مبلوتكويريس_بلوتيبيس_يفينت_نوع_RS_حالة_بلوت_نوع_كولور_طبّق": "mtools.mplotqueries.plottypes.event_type.RSStatePlotType.color_map",
    "متولس_مبلوتكويريس_بلوتيبيس_يفينت_نوع_يفينت_بلوت_نوع": "mtools.mplotqueries.plottypes.event_type.EventPlotType",
    "متولس_مبلوتكويريس_بلوتيبيس_يفينت_نوع_يفينت_بلوت_نوع_بلوت_جمّع": "mtools.mplotqueries.plottypes.event_type.EventPlotType.plot_group",
    "متولس_مبلوتكويريس_بلوتيبيس_يفينت_نوع_يفينت_بلوت_نوع_كليكيد": "mtools.mplotqueries.plottypes.event_type.EventPlotType.clicked",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_احذف_وفيرليس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.remove_overlays",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_بارس_لوجيفينتس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.parse_logevents",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_برينت_شورتكوتس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.print_shortcuts",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_بلوت": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.plot",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_توجل_ارتيست": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.toggle_artist",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_توجل_ماركير_يدجيس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.toggle_marker_edges",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_جمّع": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.group",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_حمّل_وفيرليس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.load_overlays",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ديكريس_ماركير_حجم": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.decrease_marker_size",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ديكريس_وباسيتي": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.decrease_opacity",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ساف_وفيرلي": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.save_overlay",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_شغّل": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.run",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ضبط_ماركيرسيزيس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.set_markersizes",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ضبط_وباسيتيس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.set_opacities",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_قائمة_وفيرليس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.list_overlays",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ونبريس": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.onpress",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ونبيك": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.onpick",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ينكريس_ماركير_حجم": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.increase_marker_size",
    "متولس_مبلوتكويريس_مبلوتكويريس_M_بلوت_كويريس_تول_ينكريس_وباسيتي": "mtools.mplotqueries.mplotqueries.MPlotQueriesTool.increase_opacity",
    "متولس_مبلوتكويريس_مبلوتكويريس_مين": "mtools.mplotqueries.mplotqueries.main",
    "متولس_مبلوتكويريس_مبلوتكويريس_وب_ور_كمد": "mtools.mplotqueries.mplotqueries.op_or_cmd",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول": "mtools.mlaunch.mlaunch.MLaunchTool",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_إيقاف": "mtools.mlaunch.mlaunch.MLaunchTool.stop",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_انتظار_فور": "mtools.mlaunch.mlaunch.MLaunchTool.wait_for",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_بدء": "mtools.mlaunch.mlaunch.MLaunchTool.start",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_جلب_تاجس_من_بورت": "mtools.mlaunch.mlaunch.MLaunchTool.get_tags_of_port",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_جلب_تاجيد": "mtools.mlaunch.mlaunch.MLaunchTool.get_tagged",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_جلب_مونجو_D_فيرسيون": "mtools.mlaunch.mlaunch.MLaunchTool.getMongoDVersion",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_ديسكوفير": "mtools.mlaunch.mlaunch.MLaunchTool.discover",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_ريستارت": "mtools.mlaunch.mlaunch.MLaunchTool.restart",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_شغّل": "mtools.mlaunch.mlaunch.MLaunchTool.run",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_قائمة": "mtools.mlaunch.mlaunch.MLaunchTool.list",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_كلينت": "mtools.mlaunch.mlaunch.MLaunchTool.client",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_كيل": "mtools.mlaunch.mlaunch.MLaunchTool.kill",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_هل_رونينج": "mtools.mlaunch.mlaunch.MLaunchTool.is_running",
    "متولس_ملاونتش_ملاونتش_M_لاونتش_تول_ينيت": "mtools.mlaunch.mlaunch.MLaunchTool.init",
    "متولس_ملاونتش_ملاونتش_انتظار_فور_هوست": "mtools.mlaunch.mlaunch.wait_for_host",
    "متولس_ملاونتش_ملاونتش_شوتدون_هوست": "mtools.mlaunch.mlaunch.shutdown_host",
    "متولس_ملاونتش_ملاونتش_مونجو_كونيكتيون": "mtools.mlaunch.mlaunch.MongoConnection",
    "متولس_ملاونتش_ملاونتش_مين": "mtools.mlaunch.mlaunch.main",
    "متولس_ملوجفيلتير_فيلتيرس_أساس_صفّي_أساس_صفّي": "mtools.mlogfilter.filters.base_filter.BaseFilter",
    "متولس_ملوجفيلتير_فيلتيرس_أساس_صفّي_أساس_صفّي_اكسيبت": "mtools.mlogfilter.filters.base_filter.BaseFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_أساس_صفّي_أساس_صفّي_سكيب_ريمينينج": "mtools.mlogfilter.filters.base_filter.BaseFilter.skipRemaining",
    "متولس_ملوجفيلتير_فيلتيرس_أساس_صفّي_أساس_صفّي_سيتوب": "mtools.mlogfilter.filters.base_filter.BaseFilter.setup",
    "متولس_ملوجفيلتير_فيلتيرس_تابليسكان_صفّي_تابل_سكان_صفّي": "mtools.mlogfilter.filters.tablescan_filter.TableScanFilter",
    "متولس_ملوجفيلتير_فيلتيرس_تابليسكان_صفّي_تابل_سكان_صفّي_اكسيبت": "mtools.mlogfilter.filters.tablescan_filter.TableScanFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_تاريخ_ووقت_صفّي_تاريخ_وقت_صفّي": "mtools.mlogfilter.filters.datetime_filter.DateTimeFilter",
    "متولس_ملوجفيلتير_فيلتيرس_تاريخ_ووقت_صفّي_تاريخ_وقت_صفّي_اكسيبت": "mtools.mlogfilter.filters.datetime_filter.DateTimeFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_تاريخ_ووقت_صفّي_تاريخ_وقت_صفّي_سكيب_ريمينينج": "mtools.mlogfilter.filters.datetime_filter.DateTimeFilter.skipRemaining",
    "متولس_ملوجفيلتير_فيلتيرس_تاريخ_ووقت_صفّي_تاريخ_وقت_صفّي_سيتوب": "mtools.mlogfilter.filters.datetime_filter.DateTimeFilter.setup",
    "متولس_ملوجفيلتير_فيلتيرس_تاريخ_ووقت_صفّي_كوستوم_بارس_دت": "mtools.mlogfilter.filters.datetime_filter.custom_parse_dt",
    "متولس_ملوجفيلتير_فيلتيرس_ترانساكتيون_صفّي_ترانساكتيون_صفّي": "mtools.mlogfilter.filters.transaction_filter.TransactionFilter",
    "متولس_ملوجفيلتير_فيلتيرس_ترانساكتيون_صفّي_ترانساكتيون_صفّي_اكسيبت": "mtools.mlogfilter.filters.transaction_filter.TransactionFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_سلو_صفّي_سلو_صفّي": "mtools.mlogfilter.filters.slow_filter.SlowFilter",
    "متولس_ملوجفيلتير_فيلتيرس_سلو_صفّي_سلو_صفّي_اكسيبت": "mtools.mlogfilter.filters.slow_filter.SlowFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_فاست_صفّي_فاست_صفّي": "mtools.mlogfilter.filters.fast_filter.FastFilter",
    "متولس_ملوجفيلتير_فيلتيرس_فاست_صفّي_فاست_صفّي_اكسيبت": "mtools.mlogfilter.filters.fast_filter.FastFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_كلمة_صفّي_كلمة_صفّي": "mtools.mlogfilter.filters.word_filter.WordFilter",
    "متولس_ملوجفيلتير_فيلتيرس_كلمة_صفّي_كلمة_صفّي_اكسيبت": "mtools.mlogfilter.filters.word_filter.WordFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_لوجلين_صفّي_سجل_سطر_صفّي": "mtools.mlogfilter.filters.logline_filter.LogLineFilter",
    "متولس_ملوجفيلتير_فيلتيرس_لوجلين_صفّي_سجل_سطر_صفّي_اكسيبت": "mtools.mlogfilter.filters.logline_filter.LogLineFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_لوجلين_صفّي_كوستوم_بارس_اري": "mtools.mlogfilter.filters.logline_filter.custom_parse_array",
    "متولس_ملوجفيلتير_فيلتيرس_ماسك_صفّي_ماسك_صفّي": "mtools.mlogfilter.filters.mask_filter.MaskFilter",
    "متولس_ملوجفيلتير_فيلتيرس_ماسك_صفّي_ماسك_صفّي_اكسيبت": "mtools.mlogfilter.filters.mask_filter.MaskFilter.accept",
    "متولس_ملوجفيلتير_فيلتيرس_ماسك_صفّي_ماسك_صفّي_سكيب_ريمينينج": "mtools.mlogfilter.filters.mask_filter.MaskFilter.skipRemaining",
    "متولس_ملوجفيلتير_فيلتيرس_ماسك_صفّي_ماسك_صفّي_سيتوب": "mtools.mlogfilter.filters.mask_filter.MaskFilter.setup",
    "متولس_ملوجفيلتير_ملوجفيلتير_M_سجل_صفّي_تول": "mtools.mlogfilter.mlogfilter.MLogFilterTool",
    "متولس_ملوجفيلتير_ملوجفيلتير_M_سجل_صفّي_تول_أضف_صفّي": "mtools.mlogfilter.mlogfilter.MLogFilterTool.addFilter",
    "متولس_ملوجفيلتير_ملوجفيلتير_M_سجل_صفّي_تول_شغّل": "mtools.mlogfilter.mlogfilter.MLogFilterTool.run",
    "متولس_ملوجفيلتير_ملوجفيلتير_M_سجل_صفّي_تول_لوجفيل_جينيراتور": "mtools.mlogfilter.mlogfilter.MLogFilterTool.logfile_generator",
    "متولس_ملوجفيلتير_ملوجفيلتير_مين": "mtools.mlogfilter.mlogfilter.main",
    "متولس_ملوجينفو_سيكتيونس_أساس_سيكتيون_أساس_سيكتيون": "mtools.mloginfo.sections.base_section.BaseSection",
    "متولس_ملوجينفو_سيكتيونس_أساس_سيكتيون_أساس_سيكتيون_شغّل": "mtools.mloginfo.sections.base_section.BaseSection.run",
    "متولس_ملوجينفو_سيكتيونس_ترانساكتيونس_سيكتيون_ترانساكتيون_سيكتيون": "mtools.mloginfo.sections.transactions_section.TransactionSection",
    "متولس_ملوجينفو_سيكتيونس_ترانساكتيونس_سيكتيون_ترانساكتيون_سيكتيون_شغّل": "mtools.mloginfo.sections.transactions_section.TransactionSection.run",
    "متولس_ملوجينفو_سيكتيونس_ترانساكتيونس_سيكتيون_سجل_صف": "mtools.mloginfo.sections.transactions_section.LogTuple",
    "متولس_ملوجينفو_سيكتيونس_ترانساكتيونس_سيكتيون_وب_ور_كمد": "mtools.mloginfo.sections.transactions_section.op_or_cmd",
    "متولس_ملوجينفو_سيكتيونس_رس_حالة_سيكتيون_رس_حالة_سيكتيون": "mtools.mloginfo.sections.rs_state_section.RsStateSection",
    "متولس_ملوجينفو_سيكتيونس_رس_حالة_سيكتيون_رس_حالة_سيكتيون_شغّل": "mtools.mloginfo.sections.rs_state_section.RsStateSection.run",
    "متولس_ملوجينفو_سيكتيونس_رس_معلومات_سيكتيون_رس_معلومات_سيكتيون": "mtools.mloginfo.sections.rs_info_section.RsInfoSection",
    "متولس_ملوجينفو_سيكتيونس_رس_معلومات_سيكتيون_رس_معلومات_سيكتيون_شغّل": "mtools.mloginfo.sections.rs_info_section.RsInfoSection.run",
    "متولس_ملوجينفو_سيكتيونس_ريستارت_سيكتيون_ريستارت_سيكتيون": "mtools.mloginfo.sections.restart_section.RestartSection",
    "متولس_ملوجينفو_سيكتيونس_ريستارت_سيكتيون_ريستارت_سيكتيون_شغّل": "mtools.mloginfo.sections.restart_section.RestartSection.run",
    "متولس_ملوجينفو_سيكتيونس_ستوراجيستاتس_سيكتيون_ستوراج_إحصاءات_سيكتيون": "mtools.mloginfo.sections.storagestats_section.StorageStatsSection",
    "متولس_ملوجينفو_سيكتيونس_ستوراجيستاتس_سيكتيون_ستوراج_إحصاءات_سيكتيون_شغّل": "mtools.mloginfo.sections.storagestats_section.StorageStatsSection.run",
    "متولس_ملوجينفو_سيكتيونس_ستوراجيستاتس_سيكتيون_سجل_صف": "mtools.mloginfo.sections.storagestats_section.LogTuple",
    "متولس_ملوجينفو_سيكتيونس_ستوراجيستاتس_سيكتيون_وب_ور_كمد": "mtools.mloginfo.sections.storagestats_section.op_or_cmd",
    "متولس_ملوجينفو_سيكتيونس_شاردينج_سيكتيون_تشونكس_صف": "mtools.mloginfo.sections.sharding_section.ChunksTuple",
    "متولس_ملوجينفو_سيكتيونس_شاردينج_سيكتيون_شاردينج_سيكتيون": "mtools.mloginfo.sections.sharding_section.ShardingSection",
    "متولس_ملوجينفو_سيكتيونس_شاردينج_سيكتيون_شاردينج_سيكتيون_شغّل": "mtools.mloginfo.sections.sharding_section.ShardingSection.run",
    "متولس_ملوجينفو_سيكتيونس_شاردينج_سيكتيون_قسّم_صف": "mtools.mloginfo.sections.sharding_section.SplitTuple",
    "متولس_ملوجينفو_سيكتيونس_كلينتس_سيكتيون_كلينت_سيكتيون": "mtools.mloginfo.sections.clients_section.ClientSection",
    "متولس_ملوجينفو_سيكتيونس_كلينتس_سيكتيون_كلينت_سيكتيون_شغّل": "mtools.mloginfo.sections.clients_section.ClientSection.run",
    "متولس_ملوجينفو_سيكتيونس_كورسورس_سيكتيون_سجل_صف": "mtools.mloginfo.sections.cursors_section.LogTuple",
    "متولس_ملوجينفو_سيكتيونس_كورسورس_سيكتيون_كورسور_سيكتيون": "mtools.mloginfo.sections.cursors_section.CursorSection",
    "متولس_ملوجينفو_سيكتيونس_كورسورس_سيكتيون_كورسور_سيكتيون_شغّل": "mtools.mloginfo.sections.cursors_section.CursorSection.run",
    "متولس_ملوجينفو_سيكتيونس_كورسورس_سيكتيون_وب_ور_كمد": "mtools.mloginfo.sections.cursors_section.op_or_cmd",
    "متولس_ملوجينفو_سيكتيونس_كونيكتيون_سيكتيون_كونيكتيون_سيكتيون": "mtools.mloginfo.sections.connection_section.ConnectionSection",
    "متولس_ملوجينفو_سيكتيونس_كونيكتيون_سيكتيون_كونيكتيون_سيكتيون_شغّل": "mtools.mloginfo.sections.connection_section.ConnectionSection.run",
    "متولس_ملوجينفو_سيكتيونس_كويري_سيكتيون_سجل_صف": "mtools.mloginfo.sections.query_section.LogTuple",
    "متولس_ملوجينفو_سيكتيونس_كويري_سيكتيون_كويري_سيكتيون": "mtools.mloginfo.sections.query_section.QuerySection",
    "متولس_ملوجينفو_سيكتيونس_كويري_سيكتيون_كويري_سيكتيون_شغّل": "mtools.mloginfo.sections.query_section.QuerySection.run",
    "متولس_ملوجينفو_سيكتيونس_كويري_سيكتيون_وب_ور_كمد": "mtools.mloginfo.sections.query_section.op_or_cmd",
    "متولس_ملوجينفو_سيكتيونس_مميز_سيكتيون_مميز_سيكتيون": "mtools.mloginfo.sections.distinct_section.DistinctSection",
    "متولس_ملوجينفو_سيكتيونس_مميز_سيكتيون_مميز_سيكتيون_شغّل": "mtools.mloginfo.sections.distinct_section.DistinctSection.run",
    "متولس_ملوجينفو_ملوجينفو_M_سجل_معلومات_تول": "mtools.mloginfo.mloginfo.MLogInfoTool",
    "متولس_ملوجينفو_ملوجينفو_M_سجل_معلومات_تول_شغّل": "mtools.mloginfo.mloginfo.MLogInfoTool.run",
    "متولس_ملوجينفو_ملوجينفو_مين": "mtools.mloginfo.mloginfo.main",
    "متولس_وتيل_باتيرن_جسون_2_باتيرن": "mtools.util.pattern.json2pattern",
    "متولس_وتيل_باتيرن_شيل_2_جسون": "mtools.util.pattern.shell2json",
    "متولس_وتيل_بارس_ساورسيكود_اوتبوت_فيربوس": "mtools.util.parse_sourcecode.output_verbose",
    "متولس_وتيل_بارس_ساورسيكود_جلب_كل_فيرسيونس": "mtools.util.parse_sourcecode.get_all_versions",
    "متولس_وتيل_بارس_ساورسيكود_ساورك_فيليس": "mtools.util.parse_sourcecode.source_files",
    "متولس_وتيل_بارس_ساورسيكود_سويتش_فيرسيون": "mtools.util.parse_sourcecode.switch_version",
    "متولس_وتيل_بارس_ساورسيكود_يكستراكت_لوجس": "mtools.util.parse_sourcecode.extract_logs",
    "متولس_وتيل_بروفيل_كوليكتيون_بروفيل_كوليكتيون": "mtools.util.profile_collection.ProfileCollection",
    "متولس_وتيل_بروفيل_كوليكتيون_بروفيل_كوليكتيون_التالي": "mtools.util.profile_collection.ProfileCollection.next",
    "متولس_وتيل_بريسبليت_بريسبليت": "mtools.util.presplit.presplit",
    "متولس_وتيل_برينت_تابل_برينت_تابل": "mtools.util.print_table.print_table",
    "متولس_وتيل_جراوبينج_جراوبينج": "mtools.util.grouping.Grouping",
    "متولس_وتيل_جراوبينج_جراوبينج_أضف": "mtools.util.grouping.Grouping.add",
    "متولس_وتيل_جراوبينج_جراوبينج_رتّب_حسب_حجم": "mtools.util.grouping.Grouping.sort_by_size",
    "متولس_وتيل_جراوبينج_جراوبينج_ريجراوب": "mtools.util.grouping.Grouping.regroup",
    "متولس_وتيل_جراوبينج_جراوبينج_عناصر": "mtools.util.grouping.Grouping.items",
    "متولس_وتيل_جراوبينج_جراوبينج_قيم": "mtools.util.grouping.Grouping.values",
    "متولس_وتيل_جراوبينج_جراوبينج_مفاتيح": "mtools.util.grouping.Grouping.keys",
    "متولس_وتيل_جراوبينج_جراوبينج_موف_عناصر": "mtools.util.grouping.Grouping.move_items",
    "متولس_وتيل_سجل_2_كود_سجل_2_كود_كونفيرتير": "mtools.util.log2code.Log2CodeConverter",
    "متولس_وتيل_سجل_2_كود_سجل_2_كود_كونفيرتير_كومبين": "mtools.util.log2code.Log2CodeConverter.combine",
    "متولس_وتيل_سجل_2_كود_يمبورت_ل_2_ك_دب": "mtools.util.log2code.import_l2c_db",
    "متولس_وتيل_كمدلينيتول_أساس_كمد_سطر_تول": "mtools.util.cmdlinetool.BaseCmdLineTool",
    "متولس_وتيل_كمدلينيتول_أساس_كمد_سطر_تول_حدّث_بروجريس": "mtools.util.cmdlinetool.BaseCmdLineTool.update_progress",
    "متولس_وتيل_كمدلينيتول_أساس_كمد_سطر_تول_شغّل": "mtools.util.cmdlinetool.BaseCmdLineTool.run",
    "متولس_وتيل_كمدلينيتول_سجل_ملف_تول": "mtools.util.cmdlinetool.LogFileTool",
    "متولس_وتيل_كمدلينيتول_ينبوت_ساورك_اكتيون": "mtools.util.cmdlinetool.InputSourceAction",
    "متولس_وتيل_لوجفيل_سجل_ملف": "mtools.util.logfile.LogFile",
    "متولس_وتيل_لوجفيل_سجل_ملف_التالي": "mtools.util.logfile.LogFile.next",
    "متولس_وتيل_لوجفيل_سجل_ملف_فاست_فوروارد": "mtools.util.logfile.LogFile.fast_forward",
    "متولس_وتيل_لوجكوديلين_سجل_كود_سطر": "mtools.util.logcodeline.LogCodeLine",
    "متولس_وتيل_لوجكوديلين_سجل_كود_سطر_أضف_طابق": "mtools.util.logcodeline.LogCodeLine.addMatch",
    "متولس_وتيل_لوجيفينت_تاريخ_وقت_ينكودير": "mtools.util.logevent.DateTimeEncoder",
    "متولس_وتيل_لوجيفينت_تاريخ_وقت_ينكودير_افتراضي": "mtools.util.logevent.DateTimeEncoder.default",
    "متولس_وتيل_لوجيفينت_سجل_يفينت": "mtools.util.logevent.LogEvent",
    "متولس_وتيل_لوجيفينت_سجل_يفينت_إلى_جسون": "mtools.util.logevent.LogEvent.to_json",
    "متولس_وتيل_لوجيفينت_سجل_يفينت_إلى_قاموس": "mtools.util.logevent.LogEvent.to_dict",
    "متولس_وتيل_لوجيفينت_سجل_يفينت_بارس_كل": "mtools.util.logevent.LogEvent.parse_all",
    "متولس_وتيل_لوجيفينت_سجل_يفينت_جلب_سطر_نص": "mtools.util.logevent.LogEvent.get_line_str",
    "متولس_وتيل_لوجيفينت_سجل_يفينت_دثاندلير": "mtools.util.logevent.LogEvent.dthandler",
    "متولس_وتيل_لوجيفينت_سجل_يفينت_ضبط_تاريخ_ووقت_هينت": "mtools.util.logevent.LogEvent.set_datetime_hint",
    "متولس_وتيل_لوجيفينت_سجل_يفينت_ضبط_سطر_نص": "mtools.util.logevent.LogEvent.set_line_str",
    "متولس_وتيل_هسي_تاريخ_وقت_باونداريس": "mtools.util.hci.DateTimeBoundaries",
    "متولس_وتيل_هسي_تاريخ_وقت_باونداريس_نص_2_دت": "mtools.util.hci.DateTimeBoundaries.string2dt",
    "متولس_وتيل_ينبوت_ساورك_ينبوت_ساورك": "mtools.util.input_source.InputSource",
    "متولس_وتيل_ينبوت_ساورك_ينبوت_ساورك_فاست_فوروارد": "mtools.util.input_source.InputSource.fast_forward",
}

MTOOLS_CONSTS = {
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_ماكسير": "mtools.mplotqueries.plottypes.base_type.MAXYEAR",
    "متولس_مبلوتكويريس_بلوتيبيس_أساس_نوع_مينير": "mtools.mplotqueries.plottypes.base_type.MINYEAR",
    "متولس_ملوجفيلتير_فيلتيرس_تاريخ_ووقت_صفّي_ماكسير": "mtools.mlogfilter.filters.datetime_filter.MAXYEAR",
    "متولس_ملوجفيلتير_ملوجفيلتير_ماكسير": "mtools.mlogfilter.mlogfilter.MAXYEAR",
    "متولس_ملوجفيلتير_ملوجفيلتير_مينير": "mtools.mlogfilter.mlogfilter.MINYEAR",
    "متولس_ملوجينفو_سيكتيونس_كلينتس_سيكتيون_ديليميتير": "mtools.mloginfo.sections.clients_section.DELIMITER",
    "متولس_ملوجينفو_سيكتيونس_كلينتس_سيكتيون_ونكنون": "mtools.mloginfo.sections.clients_section.UNKNOWN",
    "متولس_وتيل_بروفيل_كوليكتيون_اسيندينج": "mtools.util.profile_collection.ASCENDING",
    "متولس_وتيل_بروفيل_كوليكتيون_ديسيندينج": "mtools.util.profile_collection.DESCENDING",
}

IMPORT_MODULES = ['mtools', 'mtools.mlaunch.mlaunch', 'mtools.mlogfilter.filters.base_filter', 'mtools.mlogfilter.filters.datetime_filter', 'mtools.mlogfilter.filters.fast_filter', 'mtools.mlogfilter.filters.logline_filter', 'mtools.mlogfilter.filters.mask_filter', 'mtools.mlogfilter.filters.slow_filter', 'mtools.mlogfilter.filters.tablescan_filter', 'mtools.mlogfilter.filters.transaction_filter', 'mtools.mlogfilter.filters.word_filter', 'mtools.mlogfilter.mlogfilter', 'mtools.mloginfo.mloginfo', 'mtools.mloginfo.sections.base_section', 'mtools.mloginfo.sections.clients_section', 'mtools.mloginfo.sections.connection_section', 'mtools.mloginfo.sections.cursors_section', 'mtools.mloginfo.sections.distinct_section', 'mtools.mloginfo.sections.query_section', 'mtools.mloginfo.sections.restart_section', 'mtools.mloginfo.sections.rs_info_section', 'mtools.mloginfo.sections.rs_state_section', 'mtools.mloginfo.sections.sharding_section', 'mtools.mloginfo.sections.storagestats_section', 'mtools.mloginfo.sections.transactions_section', 'mtools.mplotqueries.mplotqueries', 'mtools.mplotqueries.plottypes.base_type', 'mtools.mplotqueries.plottypes.connchurn_type', 'mtools.mplotqueries.plottypes.event_type', 'mtools.mplotqueries.plottypes.histogram_type', 'mtools.mplotqueries.plottypes.range_type', 'mtools.mplotqueries.plottypes.scatter_type', 'mtools.util.cmdlinetool', 'mtools.util.grouping', 'mtools.util.hci', 'mtools.util.input_source', 'mtools.util.log2code', 'mtools.util.logcodeline', 'mtools.util.logevent', 'mtools.util.logfile', 'mtools.util.parse_sourcecode', 'mtools.util.pattern', 'mtools.util.presplit', 'mtools.util.print_table', 'mtools.util.profile_collection']
IMPORT_CHECK = r"(?<![\w.])(?:mtools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MTOOLS_HELP = [
    "# mtools - مكتبة mtools للغة APL",
]

_MTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mtools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MTOOLS_CONSTS:
        return MTOOLS_CONSTS[word]
    if word in MTOOLS_FUNCS:
        return MTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MTOOLS_TOKEN.sub(_mtools_replace, text)
