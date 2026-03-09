from schedule.constants import ALL_SUBJECTS_DICT
from schedule.models.base_model import Subject

from schedule.utils import build_error


def parse_subject(
    row, row_number, model_cls, sheet, error_list, row_data, required_columns
):

    course_type = sheet

    for col_name in required_columns:
        val = row_data.get(col_name)

        if val is None:
            continue

        if not isinstance(val, str):
            error_list.append(
                build_error(
                    "invalid_value",
                    sheet=sheet,
                    row=row_number,
                    column=col_name,
                    value=val,
                )
            )
            continue

        val = val.strip()
        if not val:
            continue

        valid_disciplines = ALL_SUBJECTS_DICT.get(col_name, [])
        is_custom = val not in valid_disciplines

        # ===== ここで更新 =====
        Subject.objects.update_or_create(
            subject=col_name,
            discipline=val,
            course=course_type,
            defaults={"is_custom": is_custom},
        )

    return None, error_list
