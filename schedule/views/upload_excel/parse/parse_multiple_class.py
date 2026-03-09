from schedule.models.base_model import *
from schedule.models.teacher_model import *

from schedule.utils import build_error, to_hankakku, to_zenkaku


def parse_multiple_class_row(
    row, row_number, model_cls, sheet, error_list, row_data, required_columns
):

    subject = row_data.get("教科")
    discipline = row_data.get("科目")
    grade_raw = row_data.get("学年")

    if not discipline:
        error_list.append(
            build_error("missing_value", sheet=sheet, row=row_number, column="科目")
        )

    # --- 学年チェック ---
    if not grade_raw:
        error_list.append(
            build_error("missing_value", sheet=sheet, row=row_number, column="学年")
        )
        grade = None
    else:
        grade = to_hankakku(grade_raw)
        if grade not in ["1", "2", "3"]:
            error_list.append(
                build_error(
                    "not_in_grade_list",
                    sheet=sheet,
                    row=row_number,
                    column="学年",
                    value=grade_raw,
                )
            )

    # --- 合同クラス処理 ---
    combined_classes = []
    VALID_CLASSES = [str(i) for i in range(1, 10)]

    for i in range(1, 6):
        col_name = f"合同{to_zenkaku(i)}"
        raw_val = row_data.get(col_name)

        if not raw_val:
            # 1〜2は必須、3〜5は任意
            if i <= 2:
                error_list.append(
                    build_error(
                        "missing_value", sheet=sheet, row=row_number, column=col_name
                    )
                )
            combined_classes.append(None)
            continue

        val = to_hankakku(raw_val)

        if val not in VALID_CLASSES:
            error_list.append(
                build_error(
                    "not_in_class_list",
                    sheet=sheet,
                    row=row_number,
                    column=col_name,
                    value=raw_val,
                )
            )
            combined_classes.append(None)
        else:
            combined_classes.append(val)

    # --- kwargs作成 ---
    kwargs = {
        "subject": subject,
        "discipline": discipline,
        "grade": grade,
        **{f"combined_class_{i + 1}": combined_classes[i] for i in range(5)},
    }

    obj = model_cls(**kwargs)
    return obj, error_list
