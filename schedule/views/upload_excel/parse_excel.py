from schedule.models.base_model import *
from schedule.models.class_model import *
from schedule.models.teacher_model import *

from schedule.views.upload_excel.parse.parse_base_and_course import (
    parse_base_and_course,
)
from schedule.views.upload_excel.parse.parse_subject import parse_subject
from schedule.views.upload_excel.parse.parse_single_teacher import (
    parse_single_teacher_row,
)
from schedule.views.upload_excel.parse.parse_multiple_teacher import (
    parse_multiple_teacher_row,
)
from schedule.views.upload_excel.parse.parse_student_class import (
    parse_student_class_row,
)
from schedule.views.upload_excel.parse.parse_multiple_class import (
    parse_multiple_class_row,
)
from schedule.views.upload_excel.parse.parse_meeting import parse_meeting_row

from schedule.views.upload_excel.excel_model_map import EX_SHEET_CONFIG

from schedule.utils import build_error, get_cell


def parse_row_by_sheet(row, row_number, model_cls, sheet):

    error_list = []
    config = EX_SHEET_CONFIG.get(sheet)

    if not config:
        return None, [build_error("unknown_sheet", sheet=sheet)]

    required_columns = config["columns"]

    # まず全部取得
    row_data = {col: get_cell(row, col) for col in required_columns}

    if sheet in ["普通教科", "特別教科"]:
        return parse_subject(
            row, row_number, model_cls, sheet, error_list, row_data, required_columns
        )

    elif sheet in ["学校運営"]:
        return parse_base_and_course(
            row, row_number, model_cls, sheet, error_list, row_data, required_columns
        )

    elif sheet in ["教諭・常勤講師", "時短講師", "非常勤講師"]:
        return parse_single_teacher_row(
            row, row_number, model_cls, sheet, error_list, row_data, required_columns
        )

    elif sheet in ["会議"]:
        return parse_meeting_row(
            row, row_number, model_cls, sheet, error_list, row_data, required_columns
        )

    elif sheet in ["チーム"]:
        return parse_multiple_teacher_row(
            row, row_number, model_cls, sheet, error_list, row_data, required_columns
        )

    elif sheet in ["１年履修", "２年履修", "３年履修"]:
        return parse_student_class_row(
            row, row_number, model_cls, sheet, error_list, row_data, required_columns
        )

    elif sheet in ["複数組合同授業"]:
        return parse_multiple_class_row(
            row, row_number, model_cls, sheet, error_list, row_data, required_columns
        )
    else:
        return None, [build_error("unknown_sheet_type", sheet=sheet)]
