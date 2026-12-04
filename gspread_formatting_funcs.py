"""مولّد تلقائياً — مكتبة gspread_formatting لـ APL.

مكتبة gspread_formatting للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gspread_formatting، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GSPREAD_FORMATTING_FUNCS = {
    "جسبريد_فورماتينج_باتش_باتش_وبداتير": "gspread_formatting.batch.batch_updater",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_بيانات_فاليداتيون_فور_سيل_رانجيس": "gspread_formatting.batch_update_requests.set_data_validation_for_cell_ranges",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_بيانات_فاليداتيون_فور_سيل_مدى": "gspread_formatting.batch_update_requests.set_data_validation_for_cell_range",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_رو_هيغت": "gspread_formatting.batch_update_requests.set_row_height",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_رو_هيغتس": "gspread_formatting.batch_update_requests.set_row_heights",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_فروزين": "gspread_formatting.batch_update_requests.set_frozen",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_كولومن_ويدث": "gspread_formatting.batch_update_requests.set_column_width",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_كولومن_ويدثس": "gspread_formatting.batch_update_requests.set_column_widths",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_نص_فورمات_رونس": "gspread_formatting.batch_update_requests.set_text_format_runs",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_ضبط_يمين_إلى_يسار": "gspread_formatting.batch_update_requests.set_right_to_left",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_فورمات_سيل_رانجيس": "gspread_formatting.batch_update_requests.format_cell_ranges",
    "جسبريد_فورماتينج_باتش_حدّث_ريكويستس_فورمات_سيل_مدى": "gspread_formatting.batch_update_requests.format_cell_range",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير": "gspread_formatting.batch.SpreadsheetBatchUpdater",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_بيانات_فاليداتيون_فور_سيل_رانجيس": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_data_validation_for_cell_ranges",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_بيانات_فاليداتيون_فور_سيل_مدى": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_data_validation_for_cell_range",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_رو_هيغت": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_row_height",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_رو_هيغتس": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_row_heights",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_فروزين": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_frozen",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_كولومن_ويدث": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_column_width",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_كولومن_ويدثس": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_column_widths",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_نص_فورمات_رونس": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_text_format_runs",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_ضبط_يمين_إلى_يسار": "gspread_formatting.batch.SpreadsheetBatchUpdater.set_right_to_left",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_فورمات_سيل_رانجيس": "gspread_formatting.batch.SpreadsheetBatchUpdater.format_cell_ranges",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_فورمات_سيل_مدى": "gspread_formatting.batch.SpreadsheetBatchUpdater.format_cell_range",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_فورمات_ويث_داتافرام": "gspread_formatting.batch.SpreadsheetBatchUpdater.format_with_dataframe",
    "جسبريد_فورماتينج_باتش_سبريدشيت_باتش_وبداتير_يكسيكوت": "gspread_formatting.batch.SpreadsheetBatchUpdater.execute",
    "جسبريد_فورماتينج_داتافرام_باسيك_فورماتير": "gspread_formatting.dataframe.BasicFormatter",
    "جسبريد_فورماتينج_داتافرام_باسيك_فورماتير_شاولد_فريز_هيدير": "gspread_formatting.dataframe.BasicFormatter.should_freeze_header",
    "جسبريد_فورماتينج_داتافرام_باسيك_فورماتير_فورمات_فور_بيانات_رو": "gspread_formatting.dataframe.BasicFormatter.format_for_data_row",
    "جسبريد_فورماتينج_داتافرام_باسيك_فورماتير_فورمات_فور_سيل": "gspread_formatting.dataframe.BasicFormatter.format_for_cell",
    "جسبريد_فورماتينج_داتافرام_باسيك_فورماتير_فورمات_فور_كولومن": "gspread_formatting.dataframe.BasicFormatter.format_for_column",
    "جسبريد_فورماتينج_داتافرام_باسيك_فورماتير_فورمات_فور_هيدير": "gspread_formatting.dataframe.BasicFormatter.format_for_header",
    "جسبريد_فورماتينج_داتافرام_باسيك_فورماتير_ويث_ديفاولتس": "gspread_formatting.dataframe.BasicFormatter.with_defaults",
    "جسبريد_فورماتينج_داتافرام_بيانات_فرام_فورماتير": "gspread_formatting.dataframe.DataFrameFormatter",
    "جسبريد_فورماتينج_داتافرام_بيانات_فرام_فورماتير_ريسولف_رقم_فورمات": "gspread_formatting.dataframe.DataFrameFormatter.resolve_number_format",
    "جسبريد_فورماتينج_داتافرام_بيانات_فرام_فورماتير_شاولد_فريز_هيدير": "gspread_formatting.dataframe.DataFrameFormatter.should_freeze_header",
    "جسبريد_فورماتينج_داتافرام_بيانات_فرام_فورماتير_فورمات_فور_بيانات_رو": "gspread_formatting.dataframe.DataFrameFormatter.format_for_data_row",
    "جسبريد_فورماتينج_داتافرام_بيانات_فرام_فورماتير_فورمات_فور_سيل": "gspread_formatting.dataframe.DataFrameFormatter.format_for_cell",
    "جسبريد_فورماتينج_داتافرام_بيانات_فرام_فورماتير_فورمات_فور_كولومن": "gspread_formatting.dataframe.DataFrameFormatter.format_for_column",
    "جسبريد_فورماتينج_داتافرام_بيانات_فرام_فورماتير_فورمات_فور_هيدير": "gspread_formatting.dataframe.DataFrameFormatter.format_for_header",
    "جسبريد_فورماتينج_داتافرام_بيانات_فرام_فورماتير_فورمات_ويث_داتافرام": "gspread_formatting.dataframe.DataFrameFormatter.format_with_dataframe",
    "جسبريد_فورماتينج_فونكتيونس_جلب_افتراضي_فورمات": "gspread_formatting.functions.get_default_format",
    "جسبريد_فورماتينج_فونكتيونس_جلب_بيانات_فاليداتيون_رول": "gspread_formatting.functions.get_data_validation_rule",
    "جسبريد_فورماتينج_فونكتيونس_جلب_فروزين_رو_عدد": "gspread_formatting.functions.get_frozen_row_count",
    "جسبريد_فورماتينج_فونكتيونس_جلب_فروزين_كولومن_عدد": "gspread_formatting.functions.get_frozen_column_count",
    "جسبريد_فورماتينج_فونكتيونس_جلب_نص_فورمات_رونس": "gspread_formatting.functions.get_text_format_runs",
    "جسبريد_فورماتينج_فونكتيونس_جلب_وسير_ينتيريد_فورمات": "gspread_formatting.functions.get_user_entered_format",
    "جسبريد_فورماتينج_فونكتيونس_جلب_يفيكتيف_فورمات": "gspread_formatting.functions.get_effective_format",
    "جسبريد_فورماتينج_فونكتيونس_جلب_يمين_إلى_يسار": "gspread_formatting.functions.get_right_to_left",
    "جسبريد_فورماتينج_كونديتيونالس_بولين_رول": "gspread_formatting.conditionals.BooleanRule",
    "جسبريد_فورماتينج_كونديتيونالس_بولين_شرط": "gspread_formatting.conditionals.BooleanCondition",
    "جسبريد_فورماتينج_كونديتيونالس_بولين_شرط_إلى_بروبس": "gspread_formatting.conditionals.BooleanCondition.to_props",
    "جسبريد_فورماتينج_كونديتيونالس_بيانات_فاليداتيون_رول": "gspread_formatting.conditionals.DataValidationRule",
    "جسبريد_فورماتينج_كونديتيونالس_جرادينت_رول": "gspread_formatting.conditionals.GradientRule",
    "جسبريد_فورماتينج_كونديتيونالس_جلب_كونديتيونال_فورمات_روليس": "gspread_formatting.conditionals.get_conditional_format_rules",
    "جسبريد_فورماتينج_كونديتيونالس_ريلاتيف_تاريخ": "gspread_formatting.conditionals.RelativeDate",
    "جسبريد_فورماتينج_كونديتيونالس_ريلاتيف_تاريخ_إلى_بروبس": "gspread_formatting.conditionals.RelativeDate.to_props",
    "جسبريد_فورماتينج_كونديتيونالس_شرط_قيمة": "gspread_formatting.conditionals.ConditionValue",
    "جسبريد_فورماتينج_كونديتيونالس_كونديتيونال_فورمات_رول": "gspread_formatting.conditionals.ConditionalFormatRule",
    "جسبريد_فورماتينج_كونديتيونالس_كونديتيونال_فورمات_رول_إلى_بروبس": "gspread_formatting.conditionals.ConditionalFormatRule.to_props",
    "جسبريد_فورماتينج_كونديتيونالس_كونديتيونال_فورمات_روليس": "gspread_formatting.conditionals.ConditionalFormatRules",
    "جسبريد_فورماتينج_كونديتيونالس_كونديتيونال_فورمات_روليس_أدرج": "gspread_formatting.conditionals.ConditionalFormatRules.insert",
    "جسبريد_فورماتينج_كونديتيونالس_كونديتيونال_فورمات_روليس_امسح": "gspread_formatting.conditionals.ConditionalFormatRules.clear",
    "جسبريد_فورماتينج_كونديتيونالس_كونديتيونال_فورمات_روليس_ساف": "gspread_formatting.conditionals.ConditionalFormatRules.save",
    "جسبريد_فورماتينج_كونديتيونالس_كونديتيونال_فورماتينج_كومبونينت": "gspread_formatting.conditionals.ConditionalFormattingComponent",
    "جسبريد_فورماتينج_كونديتيونالس_ينتيربولاتيون_بوينت": "gspread_formatting.conditionals.InterpolationPoint",
    "جسبريد_فورماتينج_موديلس_بادينج": "gspread_formatting.models.Padding",
    "جسبريد_فورماتينج_موديلس_بوردير": "gspread_formatting.models.Border",
    "جسبريد_فورماتينج_موديلس_بورديرس": "gspread_formatting.models.Borders",
    "جسبريد_فورماتينج_موديلس_جريد_مدى": "gspread_formatting.models.GridRange",
    "جسبريد_فورماتينج_موديلس_جريد_مدى_فروم_ا_1_مدى": "gspread_formatting.models.GridRange.from_a1_range",
    "جسبريد_فورماتينج_موديلس_رقم_فورمات": "gspread_formatting.models.NumberFormat",
    "جسبريد_فورماتينج_موديلس_سيل_فورمات": "gspread_formatting.models.CellFormat",
    "جسبريد_فورماتينج_موديلس_سيل_فورمات_كومبونينت": "gspread_formatting.models.CellFormatComponent",
    "جسبريد_فورماتينج_موديلس_فورماتينج_كومبونينت": "gspread_formatting.models.FormattingComponent",
    "جسبريد_فورماتينج_موديلس_فورماتينج_كومبونينت_أضف": "gspread_formatting.models.FormattingComponent.add",
    "جسبريد_فورماتينج_موديلس_فورماتينج_كومبونينت_إلى_بروبس": "gspread_formatting.models.FormattingComponent.to_props",
    "جسبريد_فورماتينج_موديلس_فورماتينج_كومبونينت_افيكتيد_فيلدس": "gspread_formatting.models.FormattingComponent.affected_fields",
    "جسبريد_فورماتينج_موديلس_فورماتينج_كومبونينت_تقاطع": "gspread_formatting.models.FormattingComponent.intersection",
    "جسبريد_فورماتينج_موديلس_فورماتينج_كومبونينت_فرق": "gspread_formatting.models.FormattingComponent.difference",
    "جسبريد_فورماتينج_موديلس_فورماتينج_كومبونينت_فروم_بروبس": "gspread_formatting.models.FormattingComponent.from_props",
    "جسبريد_فورماتينج_موديلس_كولور": "gspread_formatting.models.Color",
    "جسبريد_فورماتينج_موديلس_كولور_إلى_هيكس": "gspread_formatting.models.Color.toHex",
    "جسبريد_فورماتينج_موديلس_كولور_ستيل": "gspread_formatting.models.ColorStyle",
    "جسبريد_فورماتينج_موديلس_كولور_فروم_هيكس": "gspread_formatting.models.Color.fromHex",
    "جسبريد_فورماتينج_موديلس_لينك": "gspread_formatting.models.Link",
    "جسبريد_فورماتينج_موديلس_نص_روتاتيون": "gspread_formatting.models.TextRotation",
    "جسبريد_فورماتينج_موديلس_نص_فورمات": "gspread_formatting.models.TextFormat",
    "جسبريد_فورماتينج_موديلس_نص_فورمات_شغّل": "gspread_formatting.models.TextFormatRun",
}

GSPREAD_FORMATTING_CONSTS = {
    "جسبريد_فورماتينج_فونكتيونس_سبريدشيت_URL": "gspread_formatting.functions.SPREADSHEET_URL",
}

IMPORT_MODULES = ['gspread_formatting', 'gspread_formatting.batch', 'gspread_formatting.batch_update_requests', 'gspread_formatting.conditionals', 'gspread_formatting.dataframe', 'gspread_formatting.functions', 'gspread_formatting.models']
IMPORT_CHECK = r"(?<![\w.])(?:gspread_formatting)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GSPREAD_FORMATTING_HELP = [
    "# gspread_formatting - مكتبة gspread_formatting للغة APL",
]

_GSPREAD_FORMATTING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gspread_formatting_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GSPREAD_FORMATTING_CONSTS:
        return GSPREAD_FORMATTING_CONSTS[word]
    if word in GSPREAD_FORMATTING_FUNCS:
        return GSPREAD_FORMATTING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GSPREAD_FORMATTING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GSPREAD_FORMATTING_TOKEN.sub(_gspread_formatting_replace, text)
