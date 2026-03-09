from schedule.constants import WEEK, TABLE_STATUS
from schedule.models.base_model import *
from schedule.models.teacher_model import *

def parse_base_and_course(
    row, row_number, model_cls, sheet, error_list, row_data, required_columns
):

    # ===== 曜日処理 =====
    if row_number in range(2, 9):

        for day in WEEK:
            status = row_data.get(day)

            if status not in TABLE_STATUS:
                raise ValueError("曜日時限の設定に問題があります")

            Timetable.objects.update_or_create(
                day=day,
                period=row_number - 1,
                defaults={
                    "status": status
                }
            )

    # ===== 校務分掌など =====
    BASE_FIELD_CONFIG = [
        {"col": "校務分掌", "model": Duties, "field": "duties"},
        {"col": "主任", "model": Chief, "field": "chief"},
        {"col": "特別教室", "model": SpecialRoom, "field": "sp_room"},
    ]

    for config in BASE_FIELD_CONFIG:
        value = row_data.get(config["col"])

        if not value:
            continue

        config["model"].objects.update_or_create(
            **{config["field"]: value}
        )

    # ===== 学年コース =====
    GRADE_FIELD_CONFIG = [
        {"col": "１年", "model": Grade1_Course, "grade": 1},
        {"col": "２年", "model": Grade2_Course, "grade": 2},
        {"col": "３年", "model": Grade3_Course, "grade": 3},
        {"col": "教員", "model": Teacher_Course, "grade": 0},
    ]

    for config in GRADE_FIELD_CONFIG:
        value = row_data.get(config["col"])

        if not value:
            continue

        config["model"].objects.update_or_create(
            grade=config["grade"],
            class_no=row_number - 1,
            defaults={
                "course": value
            }
        )

    return None, error_list

