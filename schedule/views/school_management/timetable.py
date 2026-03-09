from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.urls import reverse

from schedule.constants import WEEK, PERIOD
from schedule.model_map import MODEL_MAP
from schedule.models.base_model import *


@require_http_methods(["GET", "POST"])
def timetable(request, page_type):

    cfg = MODEL_MAP[page_type]
    Model = MODEL_MAP[page_type]["model"]
    week = WEEK
    periods = PERIOD

    if request.method == "POST":
        for key, value in request.POST.items():
            if key.startswith("status_"):
                _, day, period = key.split("_")
                period = int(period)

                Model.objects.update_or_create(
                    day=day, period=period, defaults={"status": value}
                )
        return redirect("timetable", page_type=page_type)

    # GET処理
    statuses = {day: {p: "" for p in periods} for day in week}

    for timetable in Model.objects.all():
        day = timetable.day
        period = timetable.period
        statuses[day][period] = timetable.status

    context = {
        "WEEK": week,
        "periods": periods,
        "page_type": page_type,
        "statuses": statuses,
        "back_url": reverse("school_management"),
        **cfg,
    }

    return render(request, "schedule/input/school_management/timetable.html", context)
