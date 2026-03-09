import traceback

from django.db import transaction

from schedule.models.base_model import *
from schedule.models.teacher_model import *
from schedule.models.class_model import Teacher_Class


def import_from_dataframe(df, model, sheet_name, required_columns, row_parser):
    error_list = []
    objects = []
    row_number = None  # ← 追加

    # 列名の余白除去
    df.columns = [str(c).strip() for c in df.columns]

    if error_list:
        return error_list

    try:
        with transaction.atomic():
            if sheet_name == "学校運営":
                Timetable.objects.all().delete()
                Duties.objects.all().delete()
                Chief.objects.all().delete()
                SpecialRoom.objects.all().delete()
                Grade1_Course.objects.all().delete()
                Grade2_Course.objects.all().delete()
                Grade3_Course.objects.all().delete()
                Teacher_Course.objects.all().delete()
            elif sheet_name == "会議":
                Teacher_Class.objects.all().delete()
                Meeting_Member.objects.all().delete()
            elif sheet_name in ("普通教科", "特別教科"):
                Subject.objects.filter(course=sheet_name).delete()
            else:
                model.objects.all().delete()

            for idx, row in df.iterrows():
                row_number = idx + 2
                obj, errors = row_parser(row, row_number)
                if errors:
                    error_list.extend(errors)
                    continue
                if obj:
                    objects.append(obj)

            if objects:
                model.objects.bulk_create(objects)

    except Exception as e:
        tb = traceback.format_exc()
        error_list.append(
            f"{sheet_name}シートの{row_number}行目のデータ保存に失敗しました。\n"
            f"エラー種別: {type(e).__name__}\n"
            f"エラー内容: {str(e)}\n"
            f"発生箇所:\n{tb}"
        )

    return error_list
