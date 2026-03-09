from types import SimpleNamespace

from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.urls import reverse

from schedule.models.base_model import Subject
from schedule.models.class_model import Combined_Class
from schedule.model_map import MODEL_MAP
from schedule.utils import save_table_post_data


class CombinedClassStub:
    def __init__(self):
        self.subject = ""
        self.discipline = ""
        self.grade = ""
        self.combined_class_1 = ""
        self.combined_class_2 = ""
        self.combined_class_3 = ""
        self.combined_class_4 = ""
        self.combined_class_5 = ""


def get_display_data(existing_data, min_rows=5, stub_class=None):
    stub_class = stub_class or SimpleNamespace
    display_count = max(min_rows, len(existing_data))

    for _ in range(len(existing_data), display_count):
        existing_data.append(stub_class())

    return existing_data


@require_http_methods(["GET", "POST"])
def combined_class(request, page_type):
    Model = Combined_Class
    cfg = MODEL_MAP[page_type]
    Model = cfg["model"]

    # POST処理
    if request.method == "POST":
        fields = {
            "id": "id_{row}",
            "subject": "subject_{row}",
            "discipline": "discipline_{row}",
            "grade": "grade_{row}",
        }
        for col in range(1, 6):
            fields[f"combined_class_{col}"] = f"combined_class_{col}_{{row}}"

        return save_table_post_data(
            request, Model, fields, redirect_name="combined_class"
        )

    # GET処理
    existing_data = list(Model.objects.all().order_by("id"))
    existing_data = get_display_data(existing_data, stub_class=CombinedClassStub)

    subject_list = Subject.objects.values_list("subject", flat=True).distinct()

    discipline_dict = {}
    for s in Subject.objects.all():
        discipline_dict.setdefault(s.subject, []).append(s.discipline)

    for item in existing_data:
        item.combined_classes = [
            getattr(item, f"combined_class_{i}", "") for i in range(1, 6)
        ]

    context = {
        "existing_data": existing_data,
        "subject_list": subject_list,
        "page_type": page_type,
        "back_url": reverse("curriculum"),
        **cfg,
    }

    return render(request, "schedule/input/curriculum/combined_class.html", context)
