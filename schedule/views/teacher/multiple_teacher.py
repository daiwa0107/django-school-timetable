import json

from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.urls import reverse

from schedule.constants import MIN_ROWS_DISPLAY, ALL_SUBJECTS, ASSIGNMENT
from schedule.models.base_model import Subject, Duties, Chief
from schedule.models.teacher_model import Team_Member, Meeting_Member, Fulltime, Shorttime, Parttime
from schedule.model_map import MODEL_MAP

def generate_meeting_data(meeting_name, queryset):
    """
    会議名に一致する教員を抽出して辞書で返す
    """
    teachers = []
    for teacher in queryset:
        if (
            teacher.subject == meeting_name or
            teacher.chief == meeting_name or
            teacher.duties == meeting_name or
            getattr(teacher, "hr_teacher", "") == meeting_name
        ):
            teachers.append(teacher.name)

    return {
        "meeting_name": meeting_name,
        "teachers": teachers
    }

@require_http_methods(["GET", "POST"])
def multiple_teacher(request, page_type):
    cfg = MODEL_MAP[page_type]
    Model = MODEL_MAP[page_type]['model']

    if request.method == 'POST':
        if page_type == "team":
            Team_Member.objects.all().delete()

            row_index = 1
            while True:
                members = [request.POST.get(f"teacher_{i}_{row_index}", "").strip() for i in range(1, 6)]
                if not any(members):
                    break
                members = [m for m in members if m]
                group_name = "/".join(members)
                Team_Member.objects.create(
                    group=group_name,
                    teacher_1=members[0] if len(members) > 0 else "",
                    teacher_2=members[1] if len(members) > 1 else "",
                    teacher_3=members[2] if len(members) > 2 else "",
                    teacher_4=members[3] if len(members) > 3 else "",
                    teacher_5=members[4] if len(members) > 4 else "",
                )

                row_index += 1
        else:
            row_index = 1
            while True:
                members = [request.POST.get(f"teacher_{i}_{row_index}", "") for i in range(1, 21)]
                group_name = request.POST.get(f"group_{row_index}", "").strip()
                if not any(members):
                    break
                row_data = {f"teacher_{i}": members[i-1] if i-1 < len(members) else "" for i in range(1, 21)}
                Meeting_Member.objects.update_or_create(group=group_name, defaults=row_data)
                meeting_names = list(Meeting_Member.objects.values_list("group", flat=True))
                
                for name in meeting_names:
                    Subject.objects.get_or_create(
                        subject="会議",
                        discipline=name,
                        defaults={"course": "", "is_custom": False},
                    )
                row_index += 1

    # GET処理
    existing_data = list(Model.objects.all().order_by('id'))

    display_count = max(MIN_ROWS_DISPLAY, len(existing_data))
    for _ in range(len(existing_data), display_count):
        existing_data.append(Model())
    duties_list = Duties.objects.values_list("duties", flat=True).order_by('id')
    chief_list = Chief.objects.values_list("chief", flat=True).order_by('id')
    subject_list = list(ALL_SUBJECTS)
    meeting_names = list(duties_list) + list(chief_list) + subject_list + ASSIGNMENT
    all_teachers_queryset = list(Fulltime.objects.all().order_by('id')) + list(Shorttime.objects.all().order_by('id')) + list(Parttime.objects.all().order_by('id'))
    meeting_data_list = [generate_meeting_data(name, all_teachers_queryset) for name in meeting_names]

    context = {
        "page_type": page_type,
        "all_teachers": set(t.name for t in all_teachers_queryset),
        "existing_data": existing_data,
        "meeting_data_json": json.dumps(meeting_data_list, ensure_ascii=False, indent=2),
        "back_url": reverse("teacher"),
        **cfg,
    }

    return render(request, 'schedule/input/teacher/multiple_teacher.html', context)

