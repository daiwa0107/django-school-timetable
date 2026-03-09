from schedule.models.class_model import Teacher_Class
from schedule.models.teacher_model import Fulltime, Shorttime, Parttime, Meeting_Member

from schedule.utils import build_error,to_zenkaku

def parse_meeting_row(
    row,
    row_number,
    model_cls,
    sheet,
    error_list,
    row_data,
    required_columns
):
    meeting = row_data.get("会議名")

    member_range = range(1, 21)

    teacher_names = [
        row_data.get(f"教員{to_zenkaku(i)}")
        for i in member_range
    ]

    # ===== 教員一覧取得 =====
    all_teachers = set()
    for m in (Fulltime, Shorttime, Parttime):
        all_teachers.update(m.objects.values_list("name", flat=True))

    # ===== 存在チェック =====
    for i, name in zip(member_range, teacher_names):
        if name and name not in all_teachers:
            error_list.append(
                build_error(
                    "not_in_teacher_list",
                    sheet=sheet,
                    row=row_number,
                    column=f"教員{to_zenkaku(i)}",
                    value=name,
                )
            )

    # エラーがあれば保存しない
    if error_list:
        return None, error_list

    # ==================================================
    # ① Meeting_Member 更新
    # ==================================================
    meeting_kwargs = {
        f"teacher_{i}": teacher_names[i - 1]
        for i in member_range
    }

    Meeting_Member.objects.update_or_create(
        group=meeting,  # ← 親クラスのフィールド名に合わせる
        defaults=meeting_kwargs
    )

    # ==================================================
    # ② Teacher_Course 更新
    # ==================================================
    Teacher_Class.objects.update_or_create(
        subject="会議",
        discipline=meeting,
        course_1="教員課程",
        defaults={
            "credit": 1,
            "sp_room_1": row_data.get("特別教室１"),
            "sp_room_2": row_data.get("特別教室２"),
            "teacher_1": meeting,  # ←ここ本当にOK？
        }
    )

    # この関数では model を返さない
    return None, []