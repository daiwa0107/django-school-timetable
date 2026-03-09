import os

import pandas as pd

from django.conf import settings
from django.contrib import messages
from django.http import HttpResponse, FileResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from schedule.model_map import MODEL_MAP
from schedule.models.base_model import *
from schedule.models.class_model import *
from schedule.models.teacher_model import *

from schedule.views.upload_excel.excel_model_map import EX_SHEET_CONFIG
from schedule.views.upload_excel.import_from_dataframe import import_from_dataframe
from schedule.views.upload_excel.parse_excel import parse_row_by_sheet

from schedule.utils import build_error

def excel_upload_form(request,page_type):
    context = {
        "page_title": "Excel一括入力",
        "page_type": page_type,
        "back_url": reverse("main"),
    }
    return render(request, "schedule/input/upload_ex/upload_ex.html", context)

def import_from_excel(df, model, sheet_name):

    config = EX_SHEET_CONFIG.get(sheet_name)

    model = config["model"]

    return import_from_dataframe(
        df=df,
        model=model,
        sheet_name=sheet_name,
        required_columns=config["columns"],
        row_parser=lambda row, row_number:
        parse_row_by_sheet(row, row_number, model, sheet_name)
    )

@require_http_methods(["POST"])
def upload_excel(request):

    excel_file = request.FILES.get('excel_file')
    if not excel_file:
        return HttpResponse("ファイルが選択されていません", status=400)

    error_list = []

    try:
        count = 1

        for sheet_name, config in EX_SHEET_CONFIG.items():

            df = pd.read_excel(excel_file, sheet_name=sheet_name)

            # ===== カラムチェック =====
            required = config["columns"]
            missing_cols = [col for col in required if col not in df.columns]

            if missing_cols:
                for col in missing_cols:
                    error_list.append(build_error("column_not_found",sheet=sheet_name,column=col))
                continue

            # ===== 実行 =====
            key = config["key"]

            if key:
                model = MODEL_MAP[key]["model"]
                errors = import_from_excel(df, model, sheet_name)
            else:
                errors = import_from_excel(df, None, sheet_name)

            error_list.extend(errors)
            count += 1

    except Exception as e:
        error_list.append(f"エラー内容: {e}")

    if not error_list:
        error_list.append(build_error("success"))
    for e in error_list:
        messages.error(request, e)
        
    url = reverse('excel_upload_form', kwargs={'page_type': 'upload_ex'})
    return redirect(url)
