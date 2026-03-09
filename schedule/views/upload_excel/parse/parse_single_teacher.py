import pandas as pd

from schedule.constants import WEEK, PERIOD, ALL_SUBJECTS, ASSIGNMENT

from schedule.utils import build_error

def parse_single_teacher_row(row, row_number, model_cls, sheet, error_list, row_data, required_columns):
    name = row_data.get("名前")
    subject = row_data.get("教科")

    if not name:
        error_list.append(build_error(
            "missing_value", sheet=sheet, row=row_number, column="名前"
        ))

    if not subject:
        error_list.append(build_error(
            "missing_value", sheet=sheet, row=row_number, column="教科"
        ))
    elif subject not in ALL_SUBJECTS:
        error_list.append(build_error(
            "not_in_subject_list", sheet=sheet, row=row_number,
            column="教科", value=subject
        ))

    kwargs = {
        "name": name,
        "subject": subject,
        "chief": row_data.get("主任"),
        "duties": row_data.get("校務分掌"),
        "hr_teacher": row_data.get("担任"),
    }

    # schedule列がある場合だけ処理
    for d in WEEK:
        for p in PERIOD:
            col_name = f"{d}{p}"
            val = row_data.get(col_name)

            if val in ("×", "✕"):
                kwargs[f"{d}_{p}"] = "×"
            elif val in ("〇", "○", None, ""):
                kwargs[f"{d}_{p}"] = "〇"
            else:
                error_list.append(build_error("invalid_schedule_value",sheet=sheet,row=row_number,column=col_name,value=val))

    obj = model_cls(**kwargs)
    return obj, error_list