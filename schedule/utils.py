import pandas as pd

from django import template
from django.shortcuts import redirect

from schedule.constants import STUDENT_GRADES
from schedule.models.teacher_model import *
from schedule.models.class_model import *

register = template.Library()


def get_all_teachers_queryset():
    return list(Fulltime.objects.all()) + list(Shorttime.objects.all())


def generate_meeting_data(meeting_name, queryset):
    teachers = []

    for teacher in queryset:
        teachers = set()
        for teacher in queryset:
            if (
                teacher.subject == meeting_name
                or teacher.chief == meeting_name
                or teacher.duties == meeting_name
                or teacher.hr_teacher == meeting_name
            ):
                teachers.add(teacher.name)

    return {"meeting_name": meeting_name, "teachers": teachers}


def generate_all_meeting_data(meeting_names):
    queryset = get_all_teachers_queryset()
    return [generate_meeting_data(name, queryset) for name in meeting_names]


@register.filter
def dict_get(d, key):
    return d.get(key, "")


def get_cell(row, col):
    val = row.get(col)

    if pd.isna(val):
        return None

    return str(val).strip()


def to_zenkaku(num):
    return str(num).translate(str.maketrans("0123456789", "０１２３４５６７８９"))


def to_hankakku(val):
    if val is None or pd.isna(val):
        return None

    # 文字列化して前後空白除去
    s = str(val).strip()

    # 全角→半角
    s = s.translate(str.maketrans("０１２３４５６７８９", "0123456789"))

    # "3.0" → "3"
    if s.endswith(".0"):
        s = s[:-2]

    return s


def save_table_post_data(
    request, Model, fields, redirect_name=None, redirect_kwargs=None
):
    """
    HTMLテーブル形式のPOSTデータを受け取り、DBに保存。
    空行はスキップし、既存データは全削除。
    """
    INT_FIELDS = {
        "period",
        "grade",
        "class_no",
        "credit",
        "combined_class_1",
        "combined_class_2",
        "combined_class_3",
        "combined_class_4",
        "combined_class_5",
    }
    Model.objects.all().delete()

    # POSTデータをrowごとの辞書にまとめる
    rows_data = {}
    for key, value in request.POST.items():
        value = value.strip()
        for field, pattern in fields.items():
            if key.startswith(field + "_"):
                try:
                    row_num = int(key.split("_")[-1])
                except ValueError:
                    continue
                if field in INT_FIELDS and value != "":
                    value = int(float(value))

                rows_data.setdefault(row_num, {})[field] = value
                break

    if redirect_name:
        return redirect(redirect_name, **(redirect_kwargs or {}))


@register.filter
def get_teacher(item, i):
    return getattr(item, f"teacher_{i}", "")


def convert_class_to_subject():

    GradeSubject.objects.all().delete()  # 既存データ削除
    process_class_to_subject(Grade1_Class, grade=1)
    process_class_to_subject(Grade2_Class, grade=2)
    process_class_to_subject(Grade3_Class, grade=3)
    process_class_to_subject(Teacher_Class, grade=0)


def process_class_to_subject(ClassModel, grade):
    """
    Grade_X_Class と Teacher_Class をまとめて処理
    """
    for row in ClassModel.objects.all():
        # --- course の取り出し ---
        if grade in STUDENT_GRADES:
            courses = [getattr(row, f"course_{i}") for i in range(1, 7)]
            courses = [c for c in courses if c]
        else:
            courses = [row.course_1] if row.course_1 else []
        # --- sp_room の処理 ---
        classrooms = list(
            dict.fromkeys(
                r for r in [row.sp_room_1, row.sp_room_2] if isinstance(r, str) and r
            )
        )
        for course_value in courses:
            if not classrooms:
                GradeSubject.objects.create(
                    grade=grade,
                    course=course_value,
                    subject=row.subject,
                    discipline=row.discipline,
                    credit=row.credit,
                    sp_room=None,
                )
            else:
                GradeSubject.objects.create(
                    grade=grade,
                    course=course_value,
                    subject=row.subject,
                    discipline=row.discipline,
                    credit=row.credit,
                    sp_room=classrooms,
                )


def gcd_to_assigned_teacher():
    AssignedTeacher.objects.all().delete()
    handle_gcd(Grade1_Class, grade=1)
    handle_gcd(Grade2_Class, grade=2)
    handle_gcd(Grade3_Class, grade=3)
    handle_gcd(Teacher_Class, grade=0)


def handle_gcd(Model, grade):
    for row in Model.objects.all():
        # teacher_1 → 1組, teacher_2 → 2組 ...
        for class_no in range(1, 10):  # teacher_1〜teacher_9
            teacher = getattr(row, f"teacher_{class_no}", None)
            if not teacher:
                continue
            AssignedTeacher.objects.create(
                grade=grade,
                class_no=class_no,
                subject=row.subject,
                discipline=row.discipline,
                teacher=teacher,
            )


def gcd_to_assigned_room():
    AssignedRoom.objects.all().delete()
    handle_gcd_r(Grade1_Class, grade=1)
    handle_gcd_r(Grade2_Class, grade=2)
    handle_gcd_r(Grade3_Class, grade=3)
    handle_gcd_r(Teacher_Class, grade=0)


def handle_gcd_r(Model, grade):
    for row in Model.objects.all():
        # teacher_1 → 1組, teacher_2 → 2組 ...
        for class_no in range(1, 1):
            room = getattr(row, f"sp_room_{class_no}", None)
            if not room:
                continue
            AssignedRoom.objects.create(
                grade=grade,
                class_no=class_no,
                subject=row.subject,
                discipline=row.discipline,
                room=room,
            )


ERROR_MESSAGES = {
    "column_not_found": (
        '【場所】{sheet}シート "{column}"列\n【問題】列ヘッダーが未定義です。\n【対応】入力シートの列名を確認してください。'
    ),
    "missing_value": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】値が未入力です。\n【対応】値を入力してください。'
    ),
    "unknown_sheet": (
        "【場所】{sheet}シート\n【問題】未定義のシートです。\n【対応】シート名が正しいか確認してください。"
    ),
    "not_half_width_number": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値が全角数字です。\n【対応】半角数字で入力してください。'
    ),
    "not_in_duties_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は校務分掌として無効です。\n【対応】校務分掌に登録されている値を入力してください。'
    ),
    "not_in_chief_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は各種主任として無効です。\n【対応】各種主任の登録値を入力してください。'
    ),
    "not_in_sp_room_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は特別教室として無効です。\n【対応】特別教室の登録値を入力してください。'
    ),
    "not_in_teacher_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は教員名として無効です。\n【対応】事前に登録されている教員名を入力してください。'
    ),
    "not_in_hr_teacher_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は担任区分として無効です。\n【対応】１担・２担・３担のいずれかを入力してください。'
    ),
    "not_in_credit_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は単位数として無効です。\n【対応】1,2,3のいずれかを入力してください。'
    ),
    "not_in_grade_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は学年として無効です。\n【対応】1,2,3のいずれかを入力してください。'
    ),
    "not_in_class_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は組として無効です。\n【対応】1〜9のいずれかを入力してください。'
    ),
    "not_in_subject_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は教科として無効です。\n【対応】国語などの教科名を入力してください。'
    ),
    "not_in_discipline_list": (
        '【場所】{sheet}シート {row}行目 "{column}"列\n【問題】入力値「{value}」は科目として無効です。\n【対応】現代の国語などの科目名を入力してください。'
    ),
    "success": ("データの取り込みが正常に完了しました。"),
}


def build_error(msg_key, **kwargs):
    template = ERROR_MESSAGES[msg_key]

    if isinstance(template, tuple):
        msg = "".join(part.format(**kwargs) for part in template)
    else:
        msg = template.format(**kwargs)

    return msg
