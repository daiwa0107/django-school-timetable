from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.urls import reverse

from schedule.constants import STUDENT_GRADES, MIN_ROWS_DISPLAY

from schedule.utils import save_table_post_data
from schedule.decorators import validate_page_type


@validate_page_type
@require_http_methods(["GET", "POST"])
def course(request, page_type):
    cfg = MODEL_MAP[page_type]
    Model = MODEL_MAP[page_type]["model"]

    if request.method == "POST":
        fields = {
            "id": "id_{row}",
            "grade": "grade_{row}",
            "class_no": "class_{row}",
            "course": "course_{row}",
        }

        return save_table_post_data(
            request,
            Model,
            fields,
            redirect_name="course",
            redirect_kwargs={"page_type": page_type},
        )
    # GET処理
    existing_data = list(Model.objects.all().order_by("id"))
    grade = MODEL_MAP[page_type]["grade"]

    if grade in STUDENT_GRADES:
        min_rows = MIN_ROWS_DISPLAY
    else:
        min_rows = 1

    while len(existing_data) < min_rows:
        existing_data.append(
            Model(grade=grade, class_no=len(existing_data) + 1, course="")
        )

    context = {
        "existing_data": existing_data,
        "page_type": page_type,
        "grade": grade,
        "STUDENT_GRADES": STUDENT_GRADES,
        "back_url": reverse("school_management"),
        **cfg,
    }

    return render(request, "schedule/input/school_management/course_form.html", context)
