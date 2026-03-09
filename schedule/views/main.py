from django.shortcuts import render
from django.urls import reverse

def start(request):
    return render(request, 'schedule/start.html')

def main(request):
    # progress = check_inputs()
    progress = request.session.get("progress", {
    "base_checked": True,
    "teacher_checked": True,
    "class_checked": True,
    "timetable_checked": True,
    })

    left_links = [
        {"url_name": "school_management", "url_arg": None, "label": "学校運営", "active": True},
        {"url_name": "teacher", "url_arg": None, "label": "教員", "active": progress["base_checked"]},
        {"url_name": "curriculum", "url_arg": None, "label": "授業", "active": progress["teacher_checked"]},
        {"url_name": "excel_upload_form", "url_arg": "upload_ex", "label": "Excel一括入力", "active": True},
        {"url_name": "timetable_make", "label": "最適化・Excel出力", "active": progress["class_checked"]}
    ]
    right_links = None
    return render(request, "includes/select_with_message.html", {
        "page_title": "メイン",
        "left_panel_title": "入力",
        "left_panel_links": left_links,
        "right_panel_title": "時間割編成ログ",
        "right_panel_links": right_links,
        "back_url": reverse("start"),
    })
    

def school_management(request):
    left_links = [
        {"url_name": "timetable", "url_arg": "timetable", "label": "時限", "active": True},
        {"url_name": "role_room", "url_arg": "duties", "label": "校務分掌", "active": True},
        {"url_name": "role_room", "url_arg": "chief", "label": "主任", "active": True},
        {"url_name": "role_room", "url_arg": "sp_room", "label": "特別教室", "active": True},
        {"url_name": "subject", "url_arg": "general_subject", "label": "普通教科", "active": True},
        {"url_name": "subject", "url_arg": "speciality_subject", "label": "特別教科", "active": True},
    ]
    right_links = [
        {"url_name": "course", "url_arg": "grade1_course", "label": "１年課程", "active": True},
        {"url_name": "course", "url_arg": "grade2_course", "label": "２年課程", "active": True},
        {"url_name": "course", "url_arg": "grade3_course", "label": "３年課程", "active": True},
        {"url_name": "course", "url_arg": "teacher_course", "label": "教員課程", "active": True},
    ]
    return render(request, "includes/select.html", {
        "page_title": "学校運営",
        "left_panel_title": "基本情報",
        "left_panel_links": left_links,
        "right_panel_title": "課程情報",
        "right_panel_links": right_links,
        "back_url": reverse("main"),
    })


def curriculum(request):
    left_links = [
        {"url_name": "single_class", "url_arg": "grade1_class", "label": "１年履修", "active": True},
        {"url_name": "single_class", "url_arg": "grade2_class", "label": "２年履修", "active": True},
        {"url_name": "single_class", "url_arg": "grade3_class", "label": "３年履修", "active": True},
        {"url_name": "single_class", "url_arg": "teacher_class", "label": "教員履修", "active": True},
        {"url_name": "combined_class", "url_arg": "combined_class", "label": "複数組合同授業", "active": True},
    ]
    right_links = []
    return render(request, "includes/select.html", {
        "page_title": "授業",
        "left_panel_title": "履修",
        "left_panel_links": left_links,
        "right_panel_title": None,
        "right_panel_links": right_links,
        "back_url": reverse("main"),    
    })

def teacher(request):
    left_links = [
        {"url_name": "single_teacher", "url_arg": "fulltime", "label": "教諭・常勤講師", "active": True},
        {"url_name": "single_teacher", "url_arg": "shorttime", "label": "時短講師", "active": True},
        {"url_name": "single_teacher", "url_arg": "parttime", "label": "非常勤講師", "active": True},
    ]
    right_links = [
        {"url_name": "multiple_teacher", "url_arg": "team", "label": "チーム", "active": True},
        {"url_name": "multiple_teacher", "url_arg": "meeting", "label": "会議", "active": True},
    ]
    return render(request, "includes/select.html", {
        "page_title": "教員",
        "left_panel_title": "単一教員",
        "left_panel_links": left_links,
        "right_panel_title": "複数教員",
        "right_panel_links": right_links,
        "back_url": reverse("main"),
    })

def form(request):
    return render(request, 'main/form.html')