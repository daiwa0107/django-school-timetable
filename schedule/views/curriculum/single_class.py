from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.urls import reverse

from schedule.constants import STUDENT_GRADES, MIN_ROWS_DISPLAY
from schedule.models.base_model import Subject, SpecialRoom
from schedule.models.teacher_model import (
    Fulltime,
    Shorttime,
    Parttime,
    Team_Member,
    Meeting_Member,
)

from schedule.model_map import MODEL_MAP
from schedule.utils import save_table_post_data
from schedule.decorators import validate_page_type


class ModelStub:
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)


def get_display_data(existing_data):
    """
    テンプレート表示用のデータを補充。
    DBに保存せずに足りない行を NameStub で作成。
    """
    display_count = max(MIN_ROWS_DISPLAY, len(existing_data))
    for _ in range(len(existing_data), display_count):
        stub = ModelStub()
        stub.subject = ""
        stub.discipline = ""
        existing_data.append(stub)
    return existing_data


@require_http_methods(["GET", "POST"])
@validate_page_type
def single_class(request, page_type):

    cfg = MODEL_MAP[page_type]
    Model = cfg["model"]
    grade = cfg["grade"]

    if request.method == "POST":
        fields = {
            "id": "id_{row}",
            "subject": "subject_{row}",
            "discipline": "discipline_{row}",
            "sp_room_1": "sp_room_1_{row}",
            "sp_room_2": "sp_room_2_{row}",
            "credit": "credit_{row}",
        }
        for col in range(1, 7):
            fields[f"course_{col}"] = f"course_{col}_{{row}}"
        for col in range(1, 10):
            fields[f"teacher_{col}"] = f"teacher_{col}_{{row}}"

        return save_table_post_data(
            request,
            Model,
            fields,
            redirect_name="single_class",
            redirect_kwargs={"page_type": page_type},
        )

    # GET処理
    from collections import defaultdict

    existing_data = list(Model.objects.all().order_by("id"))
    existing_data = get_display_data(existing_data)

    sp_room_list = list(
        SpecialRoom.objects.values_list("sp_room", flat=True).order_by("id")
    )
    meeting_list = list(
        Meeting_Member.objects.values_list("group", flat=True).order_by("id")
    )

    meeting_defaults = meeting_list.copy()
    course_list = []
    course_to_classes = {}

    if grade in STUDENT_GRADES:
        course_model = cfg["course_model"]
        course_list = list(
            course_model.objects.values_list("course", flat=True).distinct()
        )
        mapping = defaultdict(list)
        for obj in course_model.objects.all():
            mapping[obj.course].append(obj.class_no)
        course_to_classes = dict(mapping)

    all_teachers = set()
    teacher_models = [Fulltime, Shorttime, Parttime]
    for model in teacher_models:
        for teacher in model.objects.all():
            all_teachers.add(teacher.name)

    for teacher in Team_Member.objects.all():
        all_teachers.add(teacher.group)

    for item in existing_data:
        item.sp_rooms = [
            getattr(item, "sp_room_1", ""),
            getattr(item, "sp_room_2", ""),
        ]
        if getattr(item, "discipline", None) is None:
            item.discipline = ""

    subject_to_disciplines = defaultdict(list)

    qs = Subject.objects.exclude(discipline__isnull=True).exclude(discipline="")

    for sub in qs:
        if sub.discipline not in subject_to_disciplines[sub.subject]:
            subject_to_disciplines[sub.subject].append(sub.discipline)
    for idx, item in enumerate(existing_data):
        if grade in STUDENT_GRADES:
            if not getattr(item, "discipline", "") and meeting_defaults:
                item.discipline = meeting_defaults[idx % len(meeting_defaults)]
        else:
            if not getattr(item, "subject", ""):
                item.subject = "会議"

        item.disciplines = subject_to_disciplines.get(item.subject, [])

    context = {
        "grade": cfg["grade"],
        "page_type": page_type,
        "existing_data": existing_data,
        "subject_list": list(subject_to_disciplines.keys()),
        "subject_to_disciplines": dict(subject_to_disciplines),
        "STUDENT_GRADES": STUDENT_GRADES,
        "course_list": course_list,
        "sp_room_list": sp_room_list,
        "all_teachers": all_teachers,
        "course_to_classes": course_to_classes,
        "back_url": reverse("curriculum"),
        **cfg,
    }

    return render(request, "schedule/input/curriculum/single_class.html", context)
