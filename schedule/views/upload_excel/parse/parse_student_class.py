from schedule.models.base_model import Subject

from schedule.constants import ALL_SUBJECTS

from schedule.utils import build_error, to_zenkaku, to_hankakku


def parse_student_class_row(
    row, row_number, model_cls, sheet, error_list, row_data, required_columns
):

    subject = row_data.get("教科")
    discipline = row_data.get("科目")
    credit = row_data.get("単位")

    subject_list = list(ALL_SUBJECTS)

    if not subject:
        error_list.append(
            build_error("missing_value", sheet=sheet, row=row_number, column="教科")
        )

    elif subject not in subject_list:
        error_list.append(
            build_error(
                "not_in_subject_list",
                sheet=sheet,
                row=row_number,
                column="教科",
                value=subject,
            )
        )

    else:
        # 教科が正しいときだけ科目を見る
        discipline_list = list(
            Subject.objects.filter(subject=subject).values_list("discipline", flat=True)
        )

        if not discipline:
            error_list.append(
                build_error("missing_value", sheet=sheet, row=row_number, column="科目")
            )
        elif discipline not in discipline_list:
            error_list.append(
                build_error(
                    "not_in_discipline_list",
                    sheet=sheet,
                    row=row_number,
                    column="科目",
                    value=discipline,
                )
            )

    credit = to_hankakku(credit)

    if not credit:
        error_list.append(
            build_error("missing_value", sheet=sheet, row=row_number, column="単位")
        )
    elif credit not in ["1", "2", "3", "4"]:
        error_list.append(
            build_error(
                "not_in_credit_list",
                sheet=sheet,
                row=row_number,
                column="単位",
                value=credit,
            )
        )

    kwargs = {
        "subject": subject,
        "discipline": discipline,
        "sp_room_1": row_data.get("特別教室１"),
        "sp_room_2": row_data.get("特別教室２"),
        "credit": credit,
        **{f"course_{i}": row_data.get(f"課程{to_zenkaku(i)}") for i in range(1, 7)},
        **{f"teacher_{i}": row_data.get(f"{to_zenkaku(i)}組") for i in range(1, 10)},
    }

    obj = model_cls(**kwargs)
    return obj, error_list
