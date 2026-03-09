from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.urls import reverse

from schedule.models.base_model import Subject

from schedule.model_map import MODEL_MAP
from schedule.decorators import validate_page_type


@validate_page_type
@require_http_methods(["GET", "POST"])
def subject(request, page_type):
    cfg = MODEL_MAP[page_type]
    subjects_combined = MODEL_MAP[page_type]["subjects_dict"]
    course_type = MODEL_MAP[page_type]["course_type"]

    num_rows = 30
    row_numbers = list(range(num_rows))

    if request.method == "POST":
        Subject.objects.filter(course=course_type).delete()

        for category, subject_list in subjects_combined.items():
            for name in subject_list:
                Subject.objects.create(
                    subject=category, discipline=name, course=course_type
                )

        for key, value in request.POST.items():
            if key.startswith("subject_"):
                parts = key.split("_")
                category = parts[1]
                discipline = value.strip()

                if discipline and discipline not in subjects_combined.get(category, []):
                    Subject.objects.create(
                        subject=category, discipline=discipline, course=course_type
                    )
        return redirect("subject", page_type=page_type)

    # GET処理
    subjects_combined_db = {}
    for category in subjects_combined.keys():
        subjects_db = Subject.objects.filter(subject=category, course=course_type)
        subjects_combined_db[category] = []

        for default_name in subjects_combined[category]:
            subjects_combined_db[category].append(
                {"name": default_name, "is_custom": True}
            )

        for s in subjects_db:
            if s.discipline not in subjects_combined[category]:
                subjects_combined_db[category].append(
                    {"name": s.discipline, "is_custom": False}
                )

    context = {
        "page_type": page_type,
        "subjects_combined": subjects_combined_db,
        "row_numbers": row_numbers,
        "back_url": reverse("school_management"),
        **cfg,
    }
    return render(request, "schedule/input/school_management/subject.html", context)
