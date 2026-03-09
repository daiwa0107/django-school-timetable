from types import SimpleNamespace

from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.urls import reverse

from schedule.constants import WEEK, MIN_ROWS_DISPLAY, PERIOD, ALL_SUBJECTS
from schedule.models.base_model import *
from schedule.models.teacher_model import *

from schedule.model_map import MODEL_MAP
from schedule.utils import save_table_post_data
from schedule.decorators import validate_page_type


class NameStub:
    def __init__(self):
        self.name = ""
        self.subject = ""
        self.teacher1 = ""
        self.teacher2 = ""
        self.teacher3 = ""
        self.teacher4 = ""
        self.teacher5 = ""
        self.duties = ""
        self.hr_teacher = ""
        for wd in WEEK:
            for period in PERIOD:
                setattr(self, f"{wd}_{period}", "")


def get_display_data(existing_data):
    """
    テンプレート表示用のデータを補充。
    DBに保存せずに足りない行を NameStub で作成。
    """
    display_count = max(MIN_ROWS_DISPLAY, len(existing_data))
    for _ in range(len(existing_data), display_count):
        existing_data.append(NameStub())
    return existing_data


@validate_page_type
@require_http_methods(["GET", "POST"])
def single_teacher(request, page_type):
    if not page_type:
        return render(request, "schedule/input/teacher/single_teacher.html")

    cfg = MODEL_MAP[page_type]
    Model = MODEL_MAP[page_type]["model"]

    if request.method == "POST":
        fields = {
            "name": "name_{row}",
            "subject": "subject_{row}",
            "chief": "chief_{row}",
            "duties": "duties_{row}",
            "hr_teacher": "hr_teacher_{row}",
            "grade": "grade_{row}",
        }

        for w in WEEK:
            for p in PERIOD:
                field_name = f"{w}_{p}"
                fields[field_name] = f"{field_name}_{{row}}"

        response = save_table_post_data(
            request,
            Model,
            fields,
            redirect_name="single_teacher",
            redirect_kwargs={"page_type": page_type},
        )
        Class_Disable.objects.all().delete()

        max_rows = 0
        for key in request.POST.keys():
            if "_" in key:
                try:
                    row_num = int(key.split("_")[-1])
                    max_rows = max(max_rows, row_num)
                except ValueError:
                    continue

        for row in range(1, max_rows + 1):
            teacher = request.POST.get(f"teacher_{row}", "").strip()
            if not teacher:
                continue

            for w in WEEK:
                for p in PERIOD:
                    key = f"{w}_{p}_{row}"
                    value = request.POST.get(key, "")
                    if value == "×":
                        Class_Disable.objects.create(teacher=teacher, day=w, period=p)

        return response

    # GET処理
    existing_data = list(Model.objects.all().order_by("id"))
    existing_data = get_display_data(existing_data)

    timetable_data = Timetable.objects.all()
    teachertable_dict = {}
    for item in existing_data:
        item_dict = {}
        for w in WEEK:
            for p in PERIOD:
                field_name = f"{w}_{p}"
                item_dict[field_name] = getattr(item, field_name)
        item.teachertable_dict = item_dict

    timetable_data = Timetable.objects.filter(status="×")
    timetable_dict = {
        f"{row['day']}_{row['period']}": "×"
        for row in timetable_data.values("day", "period")
    }

    subject_list = [SimpleNamespace(name=name) for name in ALL_SUBJECTS]
    chief_list = Chief.objects.all().order_by("id")
    duties_list = Duties.objects.all().order_by("id")

    context = {
        "existing_data": existing_data,
        "subject_list": subject_list,
        "chief_list": chief_list,
        "duties_list": duties_list,
        "page_type": page_type,
        "WEEK": WEEK,
        "period": PERIOD,
        "timetable_dict": timetable_dict,
        "teachertable_dict": teachertable_dict,
        "back_url": reverse("teacher"),
        **cfg,
    }

    return render(request, "schedule/input/teacher/single_teacher.html", context)
