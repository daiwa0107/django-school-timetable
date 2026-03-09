from schedule.models.teacher_model import Fulltime, Shorttime, Parttime

from schedule.utils import build_error,to_zenkaku

def parse_multiple_teacher_row(row, row_number, model_cls, sheet, error_list, row_data, required_columns):

    member_range = [1,2,3,4,5]
    group = row_data.get(f"チーム名")

    teacher_names = [
        row_data.get(f"教員{to_zenkaku(i)}")
        for i in member_range
    ]

    all_teachers = set()
    for m in (Fulltime, Shorttime, Parttime):
        all_teachers.update(m.objects.values_list("name", flat=True))

    for i, name in zip(member_range, teacher_names):
        if name and name not in all_teachers:
            error_list.append(build_error(
                "not_in_teacher_list",
                sheet=sheet,
                row=row_number,
                column=f"教員{to_zenkaku(i)}",
                value=name
            ))

    kwargs = {
        "group": group,
        **{
            f"teacher_{i}": teacher_names[i - 1]
            for i in member_range
        }
    }

    obj = model_cls(**kwargs)
    return obj, error_list
